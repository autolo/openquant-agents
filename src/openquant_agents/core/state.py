"""LangGraph State Definition for OpenQuant Agents"""

from typing import TypedDict, Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class SignalLevel(str, Enum):
    """Signal priority levels"""
    P0 = "P0"  # 紧急
    P1 = "P1"  # 高优先级
    P2 = "P2"  # 中优先级


class AnalysisState(TypedDict, total=False):
    """Main state managed by LangGraph"""
    
    # 输入
    query: str  # 用户查询
    created_at: str
    
    # 采集阶段
    github_trending: List[Dict[str, Any]]  # GitHub热门项目
    news_articles: List[Dict[str, Any]]  # 财经新闻
    
    # 分析阶段
    events: List[Dict[str, Any]]  # 识别的事件
    trends: List[str]  # 趋势列表
    signals: List[Dict[str, Any]]  # 分析信号
    
    # 映射阶段
    concepts: List[str]  # 概念板块
    stock_mapping: Dict[str, List[str]]  # 概念股映射
    
    # 风控阶段
    risk_score: float  # 风险评分 0-1
    position_recommendation: Dict[str, float]  # 仓位建议
    
    # 报告阶段
    report: str  # 最终报告
    recommendation: Dict[str, Any]  # 投资建议
    
    # 元数据
    error: Optional[str]
    retry_count: int
