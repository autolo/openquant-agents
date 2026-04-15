"""Agent Orchestrator using LangGraph"""

import logging
from typing import Optional

from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from openquant_agents.core.state import AnalysisState
from openquant_agents.agents import (
    CollectorAgent,
    AnalyzerAgent,
    MapperAgent,
    RiskAgent,
    ReporterAgent,
)

logger = logging.getLogger(__name__)


class AgentOrchestrator:
    """
    LangGraph-based Agent Orchestrator for Investment Analysis
    
    Orchestrates 5 specialized agents:
    - Collector: Data collection (GitHub Trending, News)
    - Analyzer: Event-driven analysis
    - Mapper: Concept stock mapping
    - RiskAgent: Position/risk management
    - Reporter: Report generation
    """
    
    def __init__(self):
        self.collector = CollectorAgent()
        self.analyzer = AnalyzerAgent()
        self.mapper = MapperAgent()
        self.risk_agent = RiskAgent()
        self.reporter = ReporterAgent()
        
        # Build LangGraph workflow
        self.graph = self._build_graph()
        self.config = {"configurable": {"thread_id": "main"}}
    
    def _build_graph(self) -> StateGraph:
        """Build the LangGraph state machine"""
        workflow = StateGraph(AnalysisState)
        
        # Add nodes
        workflow.add_node("collect", self._collect_data)
        workflow.add_node("analyze", self._analyze_events)
        workflow.add_node("map_stocks", self._map_concept_stocks)
        workflow.add_node("assess_risk", self._assess_risk)
        workflow.add_node("report", self._generate_report)
        
        # Define edges
        workflow.set_entry_point("collect")
        workflow.add_edge("collect", "analyze")
        workflow.add_edge("analyze", "map_stocks")
        workflow.add_edge("map_stocks", "assess_risk")
        workflow.add_edge("assess_risk", "report")
        workflow.add_edge("report", END)
        
        # Compile with checkpointing
        return workflow.compile(checkpointer=MemorySaver())
    
    async def _collect_data(self, state: AnalysisState) -> dict:
        """Data collection phase"""
        logger.info("Collecting data...")
        query = state.get("query", "")
        
        trending = await self.collector.fetch_github_trending()
        news = await self.collector.fetch_news(query)
        
        return {
            "github_trending": trending,
            "news_articles": news,
        }
    
    async def _analyze_events(self, state: AnalysisState) -> dict:
        """Event analysis phase"""
        logger.info("Analyzing events...")
        trending = state.get("github_trending", [])
        news = state.get("news_articles", [])
        
        events = await self.analyzer.identify_events(trending, news)
        signals = await self.analyzer.extract_signals(events)
        
        return {
            "events": events,
            "signals": signals,
        }
    
    async def _map_concept_stocks(self, state: AnalysisState) -> dict:
        """Concept stock mapping phase"""
        logger.info("Mapping concept stocks...")
        signals = state.get("signals", [])
        
        concepts = await self.mapper.extract_concepts(signals)
        mapping = await self.mapper.map_to_stocks(concepts)
        
        return {
            "concepts": concepts,
            "stock_mapping": mapping,
        }
    
    async def _assess_risk(self, state: AnalysisState) -> dict:
        """Risk assessment phase"""
        logger.info("Assessing risk...")
        signals = state.get("signals", [])
        stock_mapping = state.get("stock_mapping", {})
        
        risk_score = await self.risk_agent.calculate_risk(signals)
        positions = await self.risk_agent.recommend_position(
            stock_mapping, risk_score
        )
        
        return {
            "risk_score": risk_score,
            "position_recommendation": positions,
        }
    
    async def _generate_report(self, state: AnalysisState) -> dict:
        """Report generation phase"""
        logger.info("Generating report...")
        
        report = await self.reporter.generate(state)
        recommendation = await self.reporter.get_recommendation(state)
        
        return {
            "report": report,
            "recommendation": recommendation,
        }
    
    async def analyze(self, query: str) -> dict:
        """
        Main entry point for investment analysis
        
        Args:
            query: Investment topic or theme
            
        Returns:
            Analysis results including report and recommendations
        """
        initial_state: AnalysisState = {
            "query": query,
            "created_at": str(__import__("datetime").datetime.now()),
            "retry_count": 0,
        }
        
        result = await self.graph.ainvoke(initial_state, self.config)
        return result
