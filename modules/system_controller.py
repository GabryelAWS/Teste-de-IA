import os
import subprocess
import platform


class SystemController:
    def __init__(self):
        self.system = platform.system()
    
    def open_program(self, program_name):
        """Abre programas no Windows - AGORA FUNCIONA!"""
        
        # Mapeamento de programas para Windows
        programs = {
            'navegador': 'chrome.exe',
            'chrome': 'chrome.exe',
            'opera': 'opera.exe',
            'opera gx': 'opera.exe',
            'brave': 'brave.exe',
            'firefox': 'firefox.exe',
            'edge': 'msedge.exe',
            
            'visual studio code': 'code.exe',
            'vscode': 'code.exe',
            'code': 'code.exe',
            
            'calculadora': 'calc.exe',
            'bloco de notas': 'notepad.exe',
            'explorador': 'explorer.exe',
            'word': 'winword.exe',
            'excel': 'excel.exe'
        }
        
        program_name_lower = program_name.lower()
        
        if program_name_lower in programs:
            try:
                # Tenta abrir pelo nome do executável
                subprocess.Popen(programs[program_name_lower], shell=True)
                return f"Abri o {program_name} para você!"
            except Exception as e:
                # Se não encontrar, tenta abrir pelo nome comum
                try:
                    os.system(f'start {program_name_lower}')
                    return f"Tentando abrir {program_name}..."
                except:
                    return f"Erro: Não consegui abrir {program_name}. Ele está instalado?"
        else:
            # Tenta abrir qualquer comando
            try:
                os.system(f'start {program_name}')
                return f"Executando: {program_name}"
            except Exception as e:
                return f"Erro ao executar {program_name}: {e}"
    
    def close_program(self, program_name):
        """Fecha programas"""
        try:
            if 'navegador' in program_name.lower():
                os.system('taskkill /f /im chrome.exe')
                os.system('taskkill /f /im msedge.exe')
                os.system('taskkill /f /im opera.exe')
                return "Fechei todos os navegadores!"
            else:
                os.system(f'taskkill /f /im {program_name}.exe')
                return f"Fechei o {program_name}"
        except:
            return f"Não consegui fechar {program_name}"
    
    def system_info(self):
        """Retorna informações do sistema"""
        info = f"""
        Sistema: {self.system}
        Processador: {platform.processor()}
        """
        return info