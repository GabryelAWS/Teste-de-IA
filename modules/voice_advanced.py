import pyttsx3
import random
import json
import os

class AdvancedVoice:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.voices_config = self.load_voices_config()
        self.current_voice = None
        self.voice_history = []
        
    def load_voices_config(self):
        """Carrega configurações de vozes do arquivo JSON"""
        config_path = "config/voices.json"
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return self.get_default_config()
    
    def get_default_config(self):
        """Configuração padrão se o arquivo não existir"""
        return {
            "voice_profiles": [
                {"rate": 150, "volume": 0.8, "pitch": 100},
                {"rate": 160, "volume": 0.9, "pitch": 110},
                {"rate": 140, "volume": 0.7, "pitch": 90},
                {"rate": 170, "volume": 1.0, "pitch": 120}
            ]
        }
    
    def set_random_voice(self):
        """Define uma voz aleatória das configurações"""
        available_voices = self.voices_config['voice_profiles']
        voice_config = random.choice(available_voices)
        
        self.engine.setProperty('rate', voice_config['rate'])
        self.engine.setProperty('volume', voice_config['volume'])
        self.current_voice = voice_config
        
        # Registra no histórico
        self.voice_history.append(voice_config)
        if len(self.voice_history) > 10:
            self.voice_history.pop(0)
    
    def speak_multilingual(self, text, language='pt'):
        """Fala em múltiplos idiomas com voz aleatória"""
        # Configurações específicas do idioma
        lang_settings = self.voices_config.get('language_settings', {})
        if language in lang_settings:
            lang_config = lang_settings[language]
            self.engine.setProperty('rate', lang_config.get('rate', 150))
        
        # Voz aleatória para variedade
        self.set_random_voice()
        
        print(f"🤖 [{language.upper()}] {text}")
        self.engine.say(text)
        self.engine.runAndWait()