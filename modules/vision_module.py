import pyautogui
import cv2
import numpy as np
import threading
import time
from datetime import datetime
import os

class VisionModule:
    def __init__(self):
        self.monitoring = False
        self.current_screenshot = None
        self.screenshot_dir = "screenshots"
        self.create_directories()
    
    def create_directories(self):
        """Cria diretórios necessários"""
        if not os.path.exists(self.screenshot_dir):
            os.makedirs(self.screenshot_dir)
    
    def start_monitoring(self):
        """Inicia o monitoramento da tela"""
        self.monitoring = True
        self.monitor_thread = threading.Thread(target=self._screen_capture_loop)
        self.monitor_thread.daemon = True
        self.monitor_thread.start()
        print("📺 Monitoramento de tela iniciado")
    
    def stop_monitoring(self):
        """Para o monitoramento da tela"""
        self.monitoring = False
        print("📺 Monitoramento de tela parado")
    
    def _screen_capture_loop(self):
        """Loop de captura de tela em tempo real"""
        while self.monitoring:
            try:
                screenshot = pyautogui.screenshot()
                self.current_screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
                time.sleep(0.1)  # 10 FPS
            except Exception as e:
                print(f"Erro na captura de tela: {e}")
    
    def analyze_screen(self):
        """Analisa a tela atual"""
        if self.current_screenshot is not None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.screenshot_dir}/screen_{timestamp}.png"
            
            # Salva screenshot
            cv2.imwrite(filename, self.current_screenshot)
            
            # Análise básica da tela
            height, width, _ = self.current_screenshot.shape
            analysis = f"Tela capturada: {width}x{height} pixels. Imagem salva em {filename}"
            
            return analysis
        return "Nenhuma tela capturada no momento"
    
    def get_mouse_position(self):
        """Retorna a posição atual do mouse"""
        return pyautogui.position()
    
    def take_screenshot(self):
        """Tira uma screenshot instantânea"""
        screenshot = pyautogui.screenshot()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.screenshot_dir}/screenshot_{timestamp}.png"
        screenshot.save(filename)
        return filename