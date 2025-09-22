import schedule
import time
import threading
from datetime import datetime
from googlesearch import search
import requests
from bs4 import BeautifulSoup
import json
import os

class WebResearcher:
    def __init__(self):
        self.research_topics = [
            'tecnologia', 'programação', 'python', 'inteligência artificial',
            'investimentos', 'bolsa de valores', 'criptomoedas',
            'inglês', 'espanhol', 'linguagens programação'
        ]
        self.last_research = {}
        self.cache_file = "data/cache/research_cache.json"
        self.setup_directories()
        self.load_cache()
        self.setup_auto_research()
    
    def setup_directories(self):
        """Cria diretórios necessários"""
        os.makedirs("data/cache", exist_ok=True)
        os.makedirs("data/knowledge_base", exist_ok=True)
    
    def load_cache(self):
        """Carrega cache de pesquisas anteriores"""
        if os.path.exists(self.cache_file):
            with open(self.cache_file, 'r', encoding='utf-8') as f:
                self.last_research = json.load(f)
    
    def save_cache(self):
        """Salva cache de pesquisas"""
        with open(self.cache_file, 'w', encoding='utf-8') as f:
            json.dump(self.last_research, f, ensure_ascii=False, indent=2)
    
    def setup_auto_research(self):
        """Configura pesquisa automática em background"""
        # Pesquisa cada tópico a cada 2 horas
        for topic in self.research_topics:
            schedule.every(2).hours.do(self.research_topic, topic)
        
        # Thread para agendamentos
        self.schedule_thread = threading.Thread(target=self.run_schedules)
        self.schedule_thread.daemon = True
        self.schedule_thread.start()
    
    def run_schedules(self):
        """Executa agendamentos em background"""
        while True:
            schedule.run_pending()
            time.sleep(60)  # Verifica a cada minuto
    
    def research_topic(self, topic):
        """Pesquisa um tópico específico na internet"""
        try:
            print(f"🔍 Pesquisando: {topic}")
            
            # Pesquisa no Google
            search_query = f"{topic} atualizado 2024"
            results = list(search(search_query, num_results=3, lang='pt'))
            
            # Análise de conteúdo das páginas
            latest_info = self.analyze_content(results, topic)
            
            # Atualiza conhecimento
            self.last_research[topic] = {
                'info': latest_info,
                'timestamp': datetime.now().isoformat(),
                'sources': results
            }
            
            self.save_cache()
            print(f"✅ {topic} atualizado")
            
        except Exception as e:
            print(f"❌ Erro em {topic}: {e}")
    
    def analyze_content(self, urls, topic):
        """Analisa o conteúdo das páginas web"""
        summary = f"🔍 **Últimas informações sobre {topic}**:\n\n"
        
        for i, url in enumerate(urls, 1):
            try:
                response = requests.get(url, timeout=10, headers={
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                })
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extrai título
                title = soup.find('title')
                title_text = title.get_text() if title else f"Fonte {i}"
                
                # Extrai conteúdo relevante
                paragraphs = soup.find_all('p')
                content = ' '.join([p.get_text() for p in paragraphs[:3]])[:300] + "..."
                
                summary += f"**{i}. {title_text}**\n"
                summary += f"{content}\n\n"
                
            except Exception as e:
                summary += f"**{i}. [Conteúdo indisponível]**\n\n"
        
        return summary
    
    def get_current_knowledge(self, topic):
        """Retorna conhecimento atual sobre um tópico"""
        if topic in self.last_research:
            research = self.last_research[topic]
            return research['info']
        return f"Informações sobre {topic} serão pesquisadas automaticamente."