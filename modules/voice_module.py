import speech_recognition as sr
import pyttsx3

class VoiceModule:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.engine = pyttsx3.init()
        self.setup_voice()
    
    def setup_voice(self):
        """Configura a voz em português"""
        self.engine.setProperty('rate', 150)
        self.engine.setProperty('volume', 1.0)
    
    def speak(self, text):
        """Faz a IA falar (versão super simples que funciona)"""
        print(f"🤖 IA: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Ouve e reconhece a voz do usuário"""
        try:
            with self.microphone as source:
                print("🎤 Ouvindo...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=15)
            
            command = self.recognizer.recognize_google(audio, language='pt-BR')
            print(f"👤 Você: {command}")
            return command.lower()
        
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except Exception as e:
            print(f"Erro no reconhecimento: {e}")
            return ""