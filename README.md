# OpenQuant Agents

基于 LangGraph 的开源多 Agent 投资分析框架

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-green.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-0.2.0+-orange.svg)

## 项目定位

OpenQuant Agents 填补了开源领域缺乏专业多 Agent 投资分析框架的空白。通过 LangGraph 状态机编排，实现事件驱动的智能投资分析流程。

## 核心功能

### 1. 采集 Agent
- GitHub Trending 监控
- 财经新闻聚合
- 实时数据采集

### 2. 分析 Agent
- 事件驱动分析
- 趋势识别
- 信号提取

### 3. 映射 Agent
- 概念股智能映射
- 技术趋势 → 投资标的
- 相关性评分

### 4. 风控 Agent
- 仓位管理
- 风险评估
- 动态调仓

### 5. 报告 Agent
- 结构化分析报告
- 投资建议输出
- 定时推送

## 技术栈

- **框架**: LangGraph 0.2+
- **语言**: Python 3.11+
- **API**: FastAPI
- **状态管理**: LangGraph Checkpoint
- **向量存储**: 可选 (FAISS/Chroma)

## 架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                        LangGraph Orchestrator                   │
├─────────────┬─────────────┬─────────────┬─────────────┬───────┤
│ Collector   │ Analyzer    │ Mapper      │ Risk        │ Report│
│ Agent       │ Agent       │ Agent       │ Agent       │ Agent │
└─────────────┴─────────────┴─────────────┴─────────────┴───────┘
```

## 快速开始

### 安装

```bash
pip install openquant-agents
```

### 使用示例

```python
from openquant_agents import AgentOrchestrator

# 初始化编排器
orchestrator = AgentOrchestrator()

# 运行分析流程
result = await orchestrator.analyze("AI芯片")
print(result)
```

## 项目结构

```
openquant-agents/
├── src/
│   └── openquant_agents/
│       ├── __init__.py
│       ├── agents/
│       │   ├── __init__.py
│       │   ├── collector.py
│       │   ├── analyzer.py
│       │   ├── mapper.py
│       │   ├── risk_agent.py
│       │   └── reporter.py
│       ├── core/
│       │   ├── __init__.py
│       │   ├── orchestrator.py
│       │   └── state.py
│       └── utils/
│           ├── __init__.py
│           └── helpers.py
├── tests/
├── docs/
├── README.md
└── pyproject.toml
```

## 差异化优势

| 特性 | OpenQuant Agents | 传统方案 |
|------|------------------|---------|
| 架构 | LangGraph 状态机 | 单 Agent |
| 分析 | 事件驱动 | 规则驱动 |
| 风控 | 内置五Agent协作 | 外部独立 |
| 扩展 | 微服务架构 | 单体 |

## 评分

**7.90/10** - 市场空白明显，技术方案先进

## 贡献

欢迎提交 Issue 和 PR！

## 许可

MIT License
