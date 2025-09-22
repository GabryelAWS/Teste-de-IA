from datetime import datetime
import random

class AIBrain:
    def __init__(self):
        self.conversation_history = []
    
    def generate_response(self, user_input, context=None):
        """Gera resposta inteligente para o usuário"""
        response = self._process_intent(user_input)
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'user': user_input,
            'ia': response
        })
        return response
    
    def _process_intent(self, user_input):
        """Processa a intenção do usuário - MELHORADO!"""
        input_lower = user_input.lower()
        
        # ABRIR PROGRAMAS
        if any(word in input_lower for word in ['abrir', 'abre', 'executar', ' abra']):
            if 'navegador' in input_lower or 'chrome' in input_lower:
                return "ABRIR_NAVEGADOR"
            elif 'opera' in input_lower:
                return "ABRIR_OPERA"
            elif 'brave' in input_lower:
                return "ABRIR_BRAVE"
            elif 'vscode' in input_lower or 'visual studio' in input_lower or 'code' in input_lower:
                return "ABRIR_VSCODE"
            elif 'calculadora' in input_lower:
                return "ABRIR_CALCULADORA"
            else:
                # Tenta identificar o programa
                for program in ['navegador', 'chrome', 'opera', 'brave', 'code', 'calculadora']:
                    if program in input_lower:
                        return f"ABRIR_{program.upper()}"
                return "ABRIR_PROGRAMA"
        
        # ANALISAR TELA
        elif any(word in input_lower for word in ['tela', 'tela', 'monitor', 'ver tela', 'analisar']):
            return "ANALISAR_TELA"
        
        # INFORMAÇÕES
        elif any(word in input_lower for word in ['hora', 'horas', 'tempo']):
            current_time = datetime.now().strftime("%H:%M")
            return f"São {current_time} horas"
        
        # AJUDA
        elif any(word in input_lower for word in ['ajuda', 'ajudar', 'o que você pode']):
            return """Posso ajudar você com:
• Abrir programas (navegador, VSCode, calculadora)
• Analisar sua tela
• Informações do sistema
• Conversar sobre qualquer assunto"""
        
        # CONVERSA
        elif any(word in input_lower for word in ['oi', 'olá', 'hello', 'e aí']):
            return "Olá! Sou sua IA assistente. Pode pedir para abrir programas, analisar a tela, ou conversar!"
        
        # RESPOSTA PADRÃO MELHORADA
        else:
            responses = [
                f"Entendi: '{user_input}'. Como posso ajudar?",
                f"Interessante! Sobre '{user_input}', posso abrir programas ou analisar sua tela.",
                "Pode me pedir para abrir navegador, VSCode, ou analisar sua tela!",
                "Comando recebido! Em que posso ser útil?"
            ]
            return random.choice(responses)