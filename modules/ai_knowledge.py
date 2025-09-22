import json
import os
from datetime import datetime
from .web_researcher import WebResearcher
from .multilingual import MultilingualProcessor

class AIKnowledge:
    def __init__(self):
        self.researcher = WebResearcher()
        self.translator = MultilingualProcessor()
        self.knowledge_base = {}
        self.load_knowledge_base()
    
    def load_knowledge_base(self):
        """Carrega base de conhecimento existente"""
        base_path = "data/knowledge_base/"
        if not os.path.exists(base_path):
            os.makedirs(base_path)
        
        # Conhecimento base inicial
        self.knowledge_base = {
            'tecnologia': self.get_tech_knowledge(),
            'programacao': self.get_programming_knowledge(),
            'investimentos': self.get_investment_knowledge(),
            'linguagens': self.get_language_knowledge()
        }
    
    def get_tech_knowledge(self):
        return {
            "description": "Conhecimento em tecnologia e inovação",
            "last_updated": datetime.now().isoformat(),
            "sources": ["pesquisa_automatica"]
        }
    
    def get_programming_knowledge(self):
        return {
            "description": "Linguagens de programação e desenvolvimento",
            "last_updated": datetime.now().isoformat(), 
            "sources": ["pesquisa_automatica"]
        }
    
    def get_investment_knowledge(self):
        return {
            "description": "Mercado financeiro e investimentos",
            "last_updated": datetime.now().isoformat(),
            "sources": ["pesquisa_automatica"]
        }
    
    def get_language_knowledge(self):
        return {
            "description": "Línguas portuguesa, inglesa e espanhola",
            "last_updated": datetime.now().isoformat(),
            "sources": ["pesquisa_automatica"]
        }
    
    def generate_response(self, user_input, context=None, language='pt'):
        """Gera resposta inteligente e imparcial baseada em pesquisa"""
        # Detecta idioma
        detected_lang = self.translator.detect_language(user_input)
        
        # Identifica tópico
        topic = self.analyze_query_topic(user_input)
        
        # Pesquisa informações atualizadas
        current_knowledge = self.researcher.get_current_knowledge(topic)
        
        # Constrói resposta neutra e informativa
        response = self.build_balanced_response(user_input, current_knowledge, detected_lang)
        
        return response
    
    def analyze_query_topic(self, query):
        """Analisa a consulta para identificar o tópico principal"""
        query_lower = query.lower()
        
        topic_keywords = {
            'programacao': ['python', 'java', 'código', 'programar', 'desenvolver'],
            'tecnologia': ['tecnologia', 'computador', 'software', 'hardware', 'ai'],
            'investimentos': ['investir', 'ação', 'bolsa', 'cripto', 'dinheiro'],
            'linguagens': ['inglês', 'espanhol', 'idioma', 'traduzir', 'palavra']
        }
        
        for topic, keywords in topic_keywords.items():
            if any(keyword in query_lower for keyword in keywords):
                return topic
        
        return 'geral'
    
    def build_balanced_response(self, query, knowledge, language):
        """Constrói resposta balanceada e imparcial"""
        response = f"""🤖 **Resposta Baseada em Pesquisa Atualizada**:

📚 **Informações Encontradas**:
{knowledge}

💡 **Análise Neutra**:
Baseado nas fontes pesquisadas, posso oferecer informações atualizadas sobre o tópico. 

🔍 **Para mais detalhes**, posso pesquisar fontes específicas ou acessar informações em tempo real.

🌐 **Idioma**: {self.translator.get_language_name(language)}

*Resposta gerada automaticamente com base em múltiplas fontes*"""
        
        return response