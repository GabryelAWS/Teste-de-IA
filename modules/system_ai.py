import os
import subprocess
import psutil
from fuzzywuzzy import process
import glob

class SystemAI:
    def __init__(self):
        self.known_programs = self.scan_system_programs()
        self.search_paths = [
            os.path.expanduser("~/Desktop"),
            os.path.expanduser("~/Documents"),
            os.path.expanduser("~/Downloads"),
            "C:/Program Files",
            "C:/Program Files (x86)"
        ]
    
    def scan_system_programs(self):
        """Varre o sistema para encontrar programas instalados"""
        programs = {}
        common_locations = [
            "C:/Program Files",
            "C:/Program Files (x86)",
            os.path.expanduser("~/AppData/Local/Programs")
        ]
        
        for location in common_locations:
            if os.path.exists(location):
                for item in os.listdir(location):
                    item_path = os.path.join(location, item)
                    if os.path.isdir(item_path):
                        programs[item.lower()] = item_path
        
        # Adiciona programas comuns
        common_programs = {
            'chrome': 'C:/Program Files/Google/Chrome/Application/chrome.exe',
            'firefox': 'C:/Program Files/Mozilla Firefox/firefox.exe',
            'code': 'C:/Users/USUARIO/AppData/Local/Programs/Microsoft VS Code/Code.exe',
            'notepad': 'C:/Windows/System32/notepad.exe',
            'calculator': 'C:/Windows/System32/calc.exe'
        }
        
        programs.update(common_programs)
        return programs
    
    def find_program_autonomously(self, program_description):
        """Encontra programas de forma autônoma usando busca fuzzy"""
        # Busca aproximada nos programas conhecidos
        matches = process.extract(program_description, list(self.known_programs.keys()), limit=5)
        
        for program_name, score in matches:
            if score > 50:  # Threshold de similaridade
                program_path = self.known_programs[program_name]
                return program_path, program_name, score
        
        # Busca recursiva no sistema
        return self.deep_search_program(program_description)
    
    def deep_search_program(self, program_description):
        """Busca profunda por executáveis no sistema"""
        search_patterns = [
            f"**/*{program_description}*.exe",
            f"**/*{program_description}*.lnk",
            f"**/*{program_description}*.app"
        ]
        
        for pattern in search_patterns:
            try:
                for path in glob.glob(pattern, recursive=True):
                    if os.path.isfile(path):
                        program_name = os.path.basename(path)
                        return path, program_name, 80  # Score assumido
            except:
                continue
        
        return None, "Não encontrado", 0
    
    def execute_program(self, program_description):
        """Executa programa de forma autônoma"""
        path, name, score = self.find_program_autonomously(program_description)
        
        if path and os.path.exists(path):
            try:
                subprocess.Popen([path], shell=True)
                return f"✅ Executando: {name} (precisão: {score}%)"
            except Exception as e:
                return f"❌ Erro ao executar {name}: {e}"
        else:
            return f"❌ Programa não encontrado: {program_description}"
    
    def search_files_by_type(self, file_type, max_results=10):
        """Busca arquivos por tipo de forma autônoma"""
        extensions = {
            'documento': ['.pdf', '.doc', '.docx', '.txt', '.rtf'],
            'imagem': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
            'video': ['.mp4', '.avi', '.mkv', '.mov', '.wmv'],
            'audio': ['.mp3', '.wav', '.flac', '.aac'],
            'codigo': ['.py', '.js', '.html', '.css', '.java', '.cpp']
        }
        
        if file_type not in extensions:
            return f"Tipo de arquivo não suportado: {file_type}"
        
        found_files = []
        target_extensions = extensions[file_type]
        
        for search_path in self.search_paths:
            if os.path.exists(search_path):
                for root, dirs, files in os.walk(search_path):
                    for file in files:
                        if any(file.lower().endswith(ext) for ext in target_extensions):
                            full_path = os.path.join(root, file)
                            found_files.append(full_path)
                            if len(found_files) >= max_results:
                                return found_files
        
        return found_files if found_files else f"Nenhum {file_type} encontrado"