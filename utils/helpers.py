from datetime import datetime
import json

def log_message(message, message_type="INFO"):
    """Log de mensagens do sistema"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] [{message_type}] {message}"
    print(log_entry)
    
    # Salva em arquivo de log
    with open("ia_log.txt", "a", encoding="utf-8") as f:
        f.write(log_entry + "\n")

def save_conversation(conversation_data):
    """Salva conversa em arquivo JSON"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"conversations/conversation_{timestamp}.json"
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(conversation_data, f, ensure_ascii=False, indent=2)

def create_directories():
    """Cria diretórios necessários"""
    import os
    directories = ["screenshots", "logs", "conversations"]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"📁 Diretório criado: {directory}")