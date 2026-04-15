"""Mapper Agent - Concept Stock Mapping"""

import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


class MapperAgent:
    """
    Mapper Agent for concept stock mapping:
    - Concept extraction
    - Stock correlation
    - Investment theme mapping
    """
    
    async def extract_concepts(self, signals: List[Dict]) -> List[str]:
        """
        Extract investment concepts from signals
        
        Args:
            signals: Trading signals
            
        Returns:
            List of concept themes
        """
        logger.info("Extracting concepts...")
        
        concepts = []
        concept_keywords = {
            "AI": ["llm", "gpt", "neural", "ml"],
            "Chip": ["gpu", "semiconductor", "ai chip"],
            "Cloud": ["cloud", "saas", "infrastructure"],
        }
        
        for signal in signals:
            event_data = signal.get("event", {})
            project_name = event_data.get("project", "").lower()
            
            for concept, keywords in concept_keywords.items():
                if any(kw in project_name for kw in keywords):
                    if concept not in concepts:
                        concepts.append(concept)
        
        return concepts if concepts else ["Technology"]
    
    async def map_to_stocks(self, concepts: List[str]) -> Dict[str, List[str]]:
        """
        Map concepts to related stocks
        
        Args:
            concepts: Investment concepts
            
        Returns:
            Mapping of concepts to stock lists
        """
        logger.info("Mapping stocks...")
        
        # TODO: Integrate with stock database
        concept_stocks = {
            "AI": ["NVDA", "MSFT", "GOOGL"],
            "Chip": ["NVDA", "AMD", "INTC"],
            "Cloud": ["AMZN", "MSFT", "GOOGL"],
            "Technology": ["AAPL", "META", "TSLA"],
        }
        
        mapping = {}
        for concept in concepts:
            mapping[concept] = concept_stocks.get(concept, ["SPY"])
        
        return mapping
