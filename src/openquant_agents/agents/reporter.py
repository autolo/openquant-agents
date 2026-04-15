"""Reporter Agent - Report Generation"""

import logging
from typing import Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)


class ReporterAgent:
    """
    Reporter Agent for generating analysis reports:
    - Structured report generation
    - Investment recommendations
    - Export capabilities
    """
    
    async def generate(self, state: Dict[str, Any]) -> str:
        """
        Generate comprehensive analysis report
        
        Args:
            state: Current analysis state
            
        Returns:
            Formatted report string
        """
        logger.info("Generating report...")
        
        query = state.get("query", "Unknown")
        concepts = state.get("concepts", [])
        stock_mapping = state.get("stock_mapping", {})
        risk_score = state.get("risk_score", 0.5)
        signals = state.get("signals", [])
        
        report = f"""# OpenQuant Agents - 投资分析报告

## 基本信息
- **查询主题**: {query}
- **分析时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **识别概念**: {', '.join(concepts) if concepts else '无'}

## 信号摘要
- **信号数量**: {len(signals)}
- **风险评分**: {risk_score:.2f} ({'高风险' if risk_score > 0.6 else '中等风险' if risk_score > 0.4 else '低风险'})

## 概念股映射
"""
        
        for concept, stocks in stock_mapping.items():
            report += f"- **{concept}**: {', '.join(stocks)}\n"
        
        report += f"""
## 建议仓位
"""
        
        positions = state.get("position_recommendation", {})
        for stock, pct in positions.items():
            report += f"- {stock}: {pct*100:.1f}%\n"
        
        return report
    
    async def get_recommendation(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate investment recommendation
        
        Args:
            state: Current analysis state
            
        Returns:
            Recommendation dictionary
        """
        logger.info("Generating recommendation...")
        
        risk_score = state.get("risk_score", 0.5)
        stock_mapping = state.get("stock_mapping", {})
        
        all_stocks = []
        for stocks in stock_mapping.values():
            all_stocks.extend(stocks)
        
        return {
            "action": "BUY" if risk_score < 0.5 else "HOLD",
            "top_picks": all_stocks[:5] if all_stocks else [],
            "risk_level": "HIGH" if risk_score > 0.6 else "MEDIUM" if risk_score > 0.4 else "LOW",
            "confidence": 1.0 - risk_score,
        }
