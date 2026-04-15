"""Risk Agent - Position and Risk Management"""

import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class RiskAgent:
    """
    Risk Agent for portfolio risk management:
    - Risk scoring
    - Position sizing
    - Portfolio optimization
    """
    
    async def calculate_risk(self, signals: List[Dict]) -> float:
        """
        Calculate overall risk score
        
        Args:
            signals: Trading signals
            
        Returns:
            Risk score 0.0 (safe) to 1.0 (high risk)
        """
        logger.info("Calculating risk...")
        
        if not signals:
            return 0.5
        
        # Simple risk calculation based on signal count
        signal_count = len(signals)
        avg_confidence = sum(s.get("confidence", 0.5) for s in signals) / signal_count
        
        # Lower confidence = higher risk
        risk_score = 1.0 - (avg_confidence * 0.5)
        
        return min(max(risk_score, 0.1), 0.9)  # Clamp between 0.1 and 0.9
    
    async def recommend_position(
        self, 
        stock_mapping: Dict[str, List[str]], 
        risk_score: float
    ) -> Dict[str, float]:
        """
        Recommend position sizing based on risk
        
        Args:
            stock_mapping: Concept to stock mapping
            risk_score: Overall risk score
            
        Returns:
            Position recommendations (stock: percentage)
        """
        logger.info("Recommending positions...")
        
        # Risk-based position sizing
        base_position = 0.10  # 10% per concept max
        
        if risk_score > 0.7:
            base_position = 0.05  # High risk: reduce position
        elif risk_score < 0.4:
            base_position = 0.15  # Low risk: increase position
        
        positions = {}
        num_stocks = sum(len(stocks) for stocks in stock_mapping.values())
        
        if num_stocks > 0:
            per_stock = base_position / num_stocks
            for concept, stocks in stock_mapping.items():
                for stock in stocks:
                    if stock not in positions:
                        positions[stock] = per_stock
        
        return positions
