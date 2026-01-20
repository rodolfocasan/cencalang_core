# cencalang_core/cache.py
import hashlib
from typing import Optional





class TranslationCache:
    def __init__(self):
        self._cache = {}
    
    # Genera una clave única para la traducción
    def _generate_key(self, text: str, source: str, target: str) -> str:
        content = f"{text}|{source}|{target}"
        return hashlib.md5(content.encode()).hexdigest()
    
    # Obtiene una traducción del caché
    def get(self, text: str, source: str, target: str) -> Optional[str]:
        key = self._generate_key(text, source, target)
        return self._cache.get(key)
    
    # Guarda una traducción en el caché
    def set(self, text: str, source: str, target: str, translation: str):
        key = self._generate_key(text, source, target)
        self._cache[key] = translation
    
    # Limpia todo el caché
    def clear(self):
        self._cache.clear()
    
    # Retorna el número de traducciones en caché
    def size(self) -> int:
        return len(self._cache)


cache = TranslationCache()