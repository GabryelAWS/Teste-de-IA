from langdetect import detect
from translate import Translator

class MultilingualProcessor:
    def __init__(self):
        self.supported_languages = ['pt', 'en', 'es']
    
    def detect_language(self, text):
        """Detecta automaticamente o idioma do texto"""
        try:
            lang = detect(text)
            return lang if lang in self.supported_languages else 'pt'
        except:
            return 'pt'
    
    def translate_text(self, text, target_lang):
        """Traduz texto entre idiomas suportados"""
        if target_lang not in self.supported_languages:
            return text
        
        try:
            translator = Translator(to_lang=target_lang)
            translation = translator.translate(text)
            return translation
        except:
            return text
    
    def get_language_name(self, lang_code):
        """Retorna nome do idioma"""
        names = {'pt': 'Português', 'en': 'Inglês', 'es': 'Espanhol'}
        return names.get(lang_code, 'Português')