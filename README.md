# Cencalang Core
Librería de traducción con soporte optimizado para múltiples idiomas (incluyendo chino)





## Características
- **Google Translate**: Motor de traducción rápido y confiable
- **Sin API keys**: Completamente gratuito y sin límites estrictos
- **Soporte optimizado para chino**: Mapeo automático de códigos chinos (zh → zh-CN, zh-TW)
- **Caché inteligente**: Sistema de caché para evitar traducciones duplicadas
- **Textos largos**: División inteligente de textos largos en chunks
- **Batch translation**: Traduce múltiples textos eficientemente
- **Detección automática**: Detecta el idioma de origen automáticamente





## Instalación
```bash
pip install --upgrade git+https://github.com/rodolfocasan/cencalang_core.git
```





## Uso básico
```python
from cencalang_core import translator_service

# Traducción simple
text = "Hello world"
translated, from_cache = translator_service.translate(text, source='en', target='es')
print(translated)  # "Hola mundo"

# Traducción con detección automática
text = "Bonjour le monde"
translated, _ = translator_service.translate(text, source='auto', target='en')
print(translated)  # "Hello world"

# Traducción de textos largos
long_text = "..." * 10000
translated, _ = translator_service.translate_long_text(long_text, target='es')

# Traducción en lote
texts = ["Hello", "World", "Python"]
results = translator_service.batch_translate(texts, target='es')
for text, (translation, cached) in zip(texts, results):
    print(f"{text} -> {translation} (cached: {cached})")

# Traducción con chino (soporta múltiples formatos)
text_cn, _ = translator_service.translate("Hello world", target='zh')  # Automáticamente usa zh-CN
text_cn, _ = translator_service.translate("Hello world", target='zh-CN')  # Chino simplificado
text_cn, _ = translator_service.translate("Hello world", target='zh-TW')  # Chino tradicional
text_cn, _ = translator_service.translate("Hello world", target='chinese')  # También funciona
```





## Configuración
```python
from cencalang_core import settings

# Cambiar tamaño de chunks
settings.CHUNK_SIZE = 5000

# Cambiar timeout
settings.TIMEOUT = 60
```





## Soporte especial para chino
La librería incluye un fix para el problema de traducción al chino con Google Translate ([issue #105](https://github.com/nidhaloff/deep-translator/issues/105)). Google Translate requiere códigos específicos para chino:

- `zh` → Se mapea automáticamente a `zh-CN` (Chino simplificado)
- `zh-CN` → Chino simplificado (China continental)
- `zh-TW` → Chino tradicional (Taiwán)
- `chinese` → Se mapea automáticamente a `zh-CN`

**Ejemplo:**
```python
# Todos estos códigos funcionan correctamente
translator_service.translate("Hello", target='zh')        # Automáticamente usa zh-CN
translator_service.translate("Hello", target='zh-CN')     # Chino simplificado
translator_service.translate("Hello", target='zh-TW')     # Chino tradicional
translator_service.translate("Hello", target='chinese')   # Automáticamente usa zh-CN
```





## Idiomas soportados
La librería soporta 133+ idiomas a través de Google Translate, incluyendo:

- Español, Inglés, Francés, Alemán, Italiano, Portugués
- Chino (Simplificado y Tradicional), Japonés, Coreano
- Árabe, Hebreo, Ruso, Ucraniano
- Hindi, Bengali, Tamil, Telugu
- Y muchos más...

Para ver la lista completa:
```python
langs = translator_service.get_supported_languages()
print(langs)
```