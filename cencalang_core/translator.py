# cencalang_core/translator.py
import logging
from typing import List, Optional, Tuple
from deep_translator import GoogleTranslator

from .cache import cache
from .config import settings





logger = logging.getLogger(__name__)
class TranslatorService:
    # Mapeo para códigos de chino (fix para Google Translate)
    # Google requiere zh-CN o zh-TW específicamente, no solo 'zh'
    _ZH_MAP = {
        'zh': 'zh-CN',
        'zh-cn': 'zh-CN',
        'zh-tw': 'zh-TW',
        'chinese': 'zh-CN',
        'chinese (simplified)': 'zh-CN',
        'chinese (traditional)': 'zh-TW',
    }
    
    def __init__(self):
        self._supported_languages = None
    
    # Obtiene idiomas soportados de Google Translate
    def get_supported_languages(self) -> dict:
        if self._supported_languages is None:
            try:
                self._supported_languages = GoogleTranslator().get_supported_languages(as_dict=True)
            except Exception as e:
                logger.error(f"[!!] Error al obtener idiomas soportados: {e}")
                return {}
        return self._supported_languages
    
    # Convierte nombre de idioma a código ISO
    def get_language_code(self, language_name: str) -> Optional[str]:
        langs = self.get_supported_languages()
        language_name = language_name.lower()
        return langs.get(language_name)
    
    # Convierte código ISO a nombre de idioma
    def get_language_name(self, language_code: str) -> Optional[str]:
        langs = self.get_supported_languages()
        for name, code in langs.items():
            if code == language_code:
                return name
        return None
    
    # Verifica si un idioma está soportado
    def is_supported(self, language_code: str) -> bool:
        langs = self.get_supported_languages()
        return language_code in langs.values()
    
    # Normaliza códigos de idioma, especialmente para chino
    def _normalize_language_code(self, lang_code: str) -> str:
        # Normaliza a minúsculas para comparación
        lang_lower = lang_code.lower()
        
        # Aplica el mapeo de chino si existe
        if lang_lower in self._ZH_MAP:
            return self._ZH_MAP[lang_lower]
        return lang_code
    
    # Detecta el idioma de un texto
    def detect_language(self, text: str) -> str:
        try:
            translator = GoogleTranslator(source='auto', target='en')
            translator.translate(text[:500])
            return translator._source
        except Exception as e:
            logger.error(f"[!!] Error al detectar idioma: {e}")
            return 'unknown'
    
    # Traduce texto usando Google Translate
    def translate(self, text: str, source: str = 'auto', target: str = 'en') -> Tuple[str, bool]:
        cached_translation = cache.get(text, source, target)
        if cached_translation:
            return cached_translation, True
        
        # Normaliza códigos de idioma (especialmente chino)
        source = self._normalize_language_code(source)
        target = self._normalize_language_code(target)
        
        try:
            translator = GoogleTranslator(source=source, target=target)
            translated = translator.translate(text)
            
            # Guarda en caché
            cache.set(text, source, target, translated)
            return translated, False
        except Exception as e:
            logger.error(f"[!!] Error al traducir texto: {e}")
            raise
    
    # Traduce múltiples textos
    def batch_translate(self, texts: List[str], source: str = 'auto', target: str = 'en') -> List[Tuple[str, bool]]:
        results = []
        
        for text in texts:
            try:
                translated, cached = self.translate(text, source, target)
                results.append((translated, cached))
            except Exception as e:
                logger.error(f"[!!] Error en batch translate: {e}")
                results.append((text, False))
        return results
    
    # Traduce textos largos dividiéndolos en chunks
    def translate_long_text(self, text: str, source: str = 'auto', target: str = 'en') -> Tuple[str, bool]:
        cached_translation = cache.get(text, source, target)
        if cached_translation:
            return cached_translation, True
        
        # Si el texto es pequeño, traduce directo
        if len(text) <= settings.CHUNK_SIZE:
            return self.translate(text, source, target)
        
        # Divide el texto en chunks inteligentemente
        chunks = self._split_text_intelligently(text)
        
        # Traduce cada chunk
        translated_chunks = []
        all_cached = True
        
        for chunk in chunks:
            try:
                translated, was_cached = self.translate(chunk, source, target)
                translated_chunks.append(translated)
                if not was_cached:
                    all_cached = False
            except Exception as e:
                logger.error(f"[!!] Error al traducir chunk: {e}")
                translated_chunks.append(chunk)
                all_cached = False
        
        result = ' '.join(translated_chunks)
        
        # Guarda el resultado completo en caché
        cache.set(text, source, target, result)
        return result, all_cached
    
    # Divide texto en chunks respetando límites de oraciones
    def _split_text_intelligently(self, text: str) -> List[str]:
        chunks = []
        current_chunk = ""
        
        # Divide por oraciones
        sentences = text.replace('! ', '!|').replace('? ', '?|').replace('. ', '.|').split('|')
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            
            # Si agregar esta oración excede el límite
            if len(current_chunk) + len(sentence) + 2 > settings.CHUNK_SIZE:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                    current_chunk = ""
                
                # Si la oración sola excede el límite, divídela por palabras
                if len(sentence) > settings.CHUNK_SIZE:
                    words = sentence.split()
                    for word in words:
                        if len(current_chunk) + len(word) + 1 <= settings.CHUNK_SIZE:
                            current_chunk += word + ' '
                        else:
                            if current_chunk:
                                chunks.append(current_chunk.strip())
                            current_chunk = word + ' '
                else:
                    current_chunk = sentence + ' '
            else:
                current_chunk += sentence + ' '
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks


translator_service = TranslatorService()