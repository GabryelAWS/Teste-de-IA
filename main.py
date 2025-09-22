#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
import time
import psutil

# Configura paths
sys.path.append('modules')
sys.path.append('config') 
sys.path.append('utils')

# Importa módulos novos (com fallback para antigos)
try:
    from voice_advanced import AdvancedVoice
    from ai_knowledge import AIKnowledge
    from system_ai import SystemAI
    from web_researcher import WebResearcher
    from multilingual import MultilingualProcessor
    MODE = "AVANÇADO"
except ImportError as e:
    print(f"⚠️ Módulos avançados não disponíveis: {e}")
    from voice_module import VoiceModule as AdvancedVoice
    from ai_brain import AIBrain as AIKnowledge
    from system_controller import SystemController as SystemAI
    MODE = "BÁSICO"

from vision_module import VisionModule
from helpers import log_message, create_directories

class IndependentAI:
    def __init__(self):
        print(f"🚀 INICIANDO IA INDEPENDENTE - MODO {MODE}")
        
        # Criar diretórios
        create_directories()
        
        # Módulos principais
        self.voice = AdvancedVoice()
        self.knowledge = AIKnowledge()
        self.system = SystemAI()
        self.vision = VisionModule()
        
        if MODE == "AVANÇADO":
            self.researcher = WebResearcher()
            self.translator = MultilingualProcessor()
        
        self.active = True
        self.current_language = 'pt'
        
        log_message(f"IA Independente inicializada - Modo: {MODE}")
        print("✅ IA PRONTA PARA USO AUTÔNOMO")
    
    def process_voice_command(self, command):
        """Processa comandos de voz de forma inteligente"""
        if not command:
            return
        
        if MODE == "AVANÇADO":
            # Detecção automática de idioma
            self.current_language = self.translator.detect_language(command)
            
        # Comandos de sistema autônomos
        if any(word in command.lower() for word in ['abrir', 'executar', 'rodar', 'iniciar']):
            self.handle_system_command(command)
        
        # Pesquisa de conhecimento
        elif any(word in command.lower() for word in ['pesquisar', 'saber', 'informação', 'conhecimento']):
            self.handle_knowledge_command(command)
        
        # Análise de tela
        elif any(word in command.lower() for word in ['tela', 'monitor', 'ver tela']):
            self.handle_vision_command(command)
        
        # Comando geral
        else:
            self.handle_general_command(command)
    
    def handle_system_command(self, command):
        """Processa comandos de sistema de forma autônoma"""
        program_keywords = ['navegador', 'calculadora', 'editor', 'player', 'programa']
        program_name = self.extract_program_name(command)
        
        if any(keyword in command.lower() for keyword in program_keywords):
            result = self.system.execute_program(program_name)
            self.voice.speak_multilingual(result, self.current_language)
        else:
            response = f"Comando de sistema reconhecido: {program_name}"
            self.voice.speak_multilingual(response, self.current_language)
    
    def handle_knowledge_command(self, command):
        """Processa comandos de pesquisa de conhecimento"""
        response = self.knowledge.generate_response(command, None, self.current_language)
        self.voice.speak_multilingual(response, self.current_language)
    
    def handle_vision_command(self, command):
        """Processa comandos de visão"""
        if not self.vision.monitoring:
            self.vision.start_monitoring()
        
        analysis = self.vision.analyze_screen()
        self.voice.speak_multilingual(analysis, self.current_language)
    
    def handle_general_command(self, command):
        """Processa comandos gerais"""
        if MODE == "AVANÇADO":
            response = self.knowledge.generate_response(command, None, self.current_language)
        else:
            response = self.knowledge.generate_response(command)
        
        self.voice.speak_multilingual(response, self.current_language)
    
    def extract_program_name(self, command):
        """Extrai nome do programa do comando"""
        words = command.lower().split()
        keywords = ['abrir', 'executar', 'rodar', 'iniciar']
        
        for i, word in enumerate(words):
            if word in keywords and i + 1 < len(words):
                return ' '.join(words[i+1:])
        
        return command
    
    def run(self):
        """Loop principal da IA independente"""
        welcome_message = """
🤖 IA INDEPENDENTE ATIVADA 🚀
- Pesquisa automática na internet ✅
- Execução autônoma de programas ✅  
- Suporte a múltiplos idiomas ✅
- Vozes aleatórias variadas ✅
- Conhecimento sempre atualizado ✅

Pronta para comandos de voz...
        """
        print(welcome_message)
        
        self.voice.speak_multilingual(
            "IA Independente ativada com sucesso. Pronta para assistir com autonomia completa.",
            self.current_language
        )
        
        while self.active:
            try:
                # Simulação de comando de voz (substituir por reconhecimento real)
                command = input("\n🎤 Digite comando (ou 'sair'): ")
                
                if command.lower() in ['sair', 'parar', 'exit']:
                    self.active = False
                else:
                    self.process_voice_command(command)
                    
            except KeyboardInterrupt:
                self.active = False
            except Exception as e:
                log_message(f"Erro: {e}", "ERROR")
                self.voice.speak_multilingual("Ocorreu um erro. Continuando...", self.current_language)
        
        self.shutdown()
    
    def shutdown(self):
        """Encerramento graceful da IA"""
        if hasattr(self, 'vision'):
            self.vision.stop_monitoring()
        
        self.voice.speak_multilingual("IA Independente encerrada. Até logo!", self.current_language)
        log_message("IA encerrada pelo usuário")

if __name__ == "__main__":
    try:
        ia = IndependentAI()
        ia.run()
    except Exception as e:
        print(f"❌ ERRO CRÍTICO: {e}")
        input("Pressione Enter para sair...")