# 🌾 AgroCrab AI
## A Multi-Agent Agricultural Intelligence System Powered by Google Gemini

<div align="center">

![Version](https://img.shields.io/badge/version-0.3.5-blue)
![Python](https://img.shields.io/badge/Python-3.12+-brightgreen)
![Google Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![Multi-Agent](https://img.shields.io/badge/Architecture-Multi--Agent-success)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-blue)

### 🌱 Building the Future of AI-Powered Agriculture

**AgroCrab AI is an intelligent multi-agent system that helps farmers make better agricultural decisions through autonomous planning, specialized AI agents, structured reasoning, and Retrieval-Augmented Generation (RAG).**

Built with **Google Gemini**, Python, and a scalable agent architecture for the **Google × Kaggle AI Agent Vibe Coding Challenge**.

---

</div>

# 📖 Overview

Agriculture is one of the world's most important industries, yet millions of farmers still struggle to access timely, reliable, and personalized agricultural guidance.

Most AI assistants provide generic answers because they rely on a single language model with no domain specialization.

**AgroCrab AI takes a different approach.**

Instead of asking one AI model to do everything, AgroCrab AI coordinates multiple specialized AI agents that collaborate to solve agricultural problems.

Each agent is responsible for a specific domain, such as:

- 🌦 Weather Analysis
- 🌱 Crop Recommendation
- 🌿 Plant Health
- 💰 Farm Economics
- 📈 Market Intelligence

A central **Coordinator Agent** first understands the user's request, creates an execution plan, selects only the required specialists, and then an **Orchestrator** executes them to produce one coherent response.

This architecture enables:

- Better reasoning
- Domain specialization
- Easier scalability
- Lower hallucination risk
- Structured AI outputs
- Future tool integration
- Future persistent memory
- Future Model Context Protocol (MCP) support

---

# 🎯 Problem Statement

Farmers frequently need answers that combine information from multiple agricultural domains.

For example:

> "Should I plant maize next month considering rainfall, fertilizer cost, expected market price, and disease risk?"

A traditional chatbot attempts to answer everything in one prompt.

AgroCrab AI instead:

1. Understands the user's intention.
2. Creates an execution plan.
3. Chooses only the necessary specialist agents.
4. Executes them independently.
5. Combines their knowledge into one intelligent recommendation.

This mirrors how a team of agricultural experts would collaborate in the real world.

---

# 🚀 Why AgroCrab AI?

AgroCrab AI is designed as a true AI agent system rather than a simple chatbot.

## ✅ Multi-Agent Architecture

Specialized AI agents perform focused reasoning instead of relying on one large prompt.

---

## ✅ Intelligent Coordination

A Coordinator Agent analyzes every request before deciding which specialists should execute.

---

## ✅ Dynamic Workflow Planning

The execution plan changes depending on the user's question.

Not every request needs every agent.

---

## ✅ Structured Outputs

Every AI response is validated using Pydantic models to ensure consistent, machine-readable outputs.

---

## ✅ Google Gemini Powered

AgroCrab AI uses Google's Gemini models for reasoning, planning, and specialist intelligence.

---

## ✅ Designed for Agriculture

Unlike general-purpose assistants, AgroCrab AI is built specifically for agricultural decision support.

---

## ✅ Retrieval-Augmented Generation (Sprint 3.5)

AgroCrab AI is evolving toward evidence-based responses by retrieving trusted agricultural documents before generating recommendations.

---

## ✅ Memory & Tool Ready

The architecture is intentionally designed to support:

- Persistent conversation memory
- External tools
- Knowledge retrieval
- MCP integrations
- Agricultural APIs
- Sensor data

without major architectural changes.

---

# ✨ Current Features

## 🤖 AI Coordination

- Intelligent Coordinator Agent
- Dynamic workflow planning
- Agent orchestration
- Structured execution pipeline

---

## 🌦 Weather Intelligence

- Weather reasoning
- Seasonal interpretation
- Agricultural weather guidance

---

## 🌱 Crop Advisory

- Crop recommendation
- Planting guidance
- Agricultural best practices

---

## 🌿 Plant Health

- Disease guidance
- Pest recommendations
- Plant care reasoning

---

## 💰 Farm Economics

- Cost considerations
- Economic recommendations
- Agricultural profitability guidance

---

## 📈 Market Intelligence

- Market awareness
- Agricultural pricing insights
- Business-oriented farming advice

---

## 🛡 Reliability

- Structured JSON outputs
- Automatic validation
- Retry mechanisms
- Error handling
- Logging
- Type-safe models

---

# 🏗 System Architecture

```text
                              Farmer
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │     Coordinator Agent   │
                    └─────────────────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │     Execution Planner   │
                    └─────────────────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │      Orchestrator       │
                    └─────────────────────────┘
         ┌──────────────┬──────────────┬──────────────┬──────────────┬──────────────┐
         ▼              ▼              ▼              ▼              ▼
 ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
 │ Weather     │ │ Crop        │ │ Plant       │ │ Economics   │ │ Market      │
 │ Agent       │ │ Advisor     │ │ Health      │ │ Agent       │ │ Agent       │
 └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘
         └──────────────┬──────────────┬──────────────┬──────────────┬──────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │ Unified AI Response     │
                    └─────────────────────────┘
                                 │
                                 ▼
                              Farmer
```

---

# 🧠 AI Workflow

Every user request follows the same intelligent pipeline.

```text
User Question
      │
      ▼
Coordinator analyzes intent
      │
      ▼
Execution plan generated
      │
      ▼
Required specialist agents selected
      │
      ▼
Agents execute independently
      │
      ▼
Results collected
      │
      ▼
Unified structured response
      │
      ▼
Returned to the user
```

This architecture allows AgroCrab AI to scale from a handful of specialist agents today to dozens of specialized agricultural experts in the future without redesigning the system.

---

# 📂 Repository Structure

AgroCrab AI follows a modular architecture that separates planning, orchestration, AI agents, retrieval, shared utilities, and future integrations.

```text
AgroCrab/
│
├── agents/
│   ├── base_agent.py
│   ├── crop_advisor_agent.py
│   ├── weather_agent.py
│   ├── plant_health_agent.py
│   ├── economics_agent.py
│   ├── market_agent.py
│   ├── parser.py
│   └── response_models.py
│
├── coordinator/
│   ├── coordinator.py
│   ├── parser.py
│   ├── prompt.py
│   └── schema.py
│
├── orchestration/
│   ├── orchestrator.py
│   └── models.py
│
├── workflow/
│   └── workflow.py
│
├── rag_engine/
│   ├── ingestion/
│   ├── retrieval/
│   ├── vector_store/
│   ├── knowledge/
│   └── prompts/
│
├── tools/
│   ├── registry.py
│   ├── weather_tool.py
│   ├── calculator.py
│   └── search.py
│
├── memory/
│   ├── conversation.py
│   ├── store.py
│   └── models.py
│
├── shared/
│   ├── logger.py
│   ├── models.py
│   ├── constants.py
│   └── utils.py
│
├── docs/
│
├── tests/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
└── .env
```

---

# ⚙️ Core Components

| Component | Responsibility |
|------------|----------------|
| Coordinator | Understands the user's request and creates an execution plan |
| Workflow | Coordinates the complete AI pipeline |
| Orchestrator | Executes the selected specialist agents |
| Specialist Agents | Solve domain-specific agricultural problems |
| Shared Models | Common Pydantic models used across the project |
| RAG Engine | Retrieves trusted agricultural knowledge before generation |
| Memory | Stores conversation context for future reasoning |
| Tools | External capabilities available to agents |

---

# 🚀 Getting Started

## Prerequisites

Before running AgroCrab AI, ensure you have:

- Python **3.12+**
- Git
- Google Gemini API Key
- pip

---

## Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AgroCrab.git

cd AgroCrab
```

---

## Create a Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_API_KEY

MODEL_NAME=gemini-2.5-flash

TEMPERATURE=0.2

TOP_P=0.95

MAX_OUTPUT_TOKENS=2048

LOG_LEVEL=INFO
```

Never commit your API key to GitHub.

---

# ▶️ Running AgroCrab AI

Run the application:

```bash
python app.py
```

or

```bash
python main.py
```

depending on your entry point.

---

# 💬 Example Query

```
I live in northern Nigeria.

The rainy season is beginning.

Should I plant maize or sorghum?

Also tell me the likely market outlook.
```

---

# 🧠 What Happens Internally?

AgroCrab AI performs the following reasoning steps:

1. Reads the user's request.
2. Determines the user's intent.
3. Creates an execution plan.
4. Chooses the required specialist agents.
5. Executes each agent independently.
6. Combines the specialist outputs.
7. Returns one coherent response.

This allows the system to perform complex agricultural reasoning while keeping each specialist focused on its own domain.

---

# 🌾 Example Agent Selection

### User asks

> Which crop should I plant next month?

Selected Agents

- ✅ Weather Agent
- ✅ Crop Advisor Agent

Skipped

- Economics Agent
- Market Agent
- Plant Health Agent

---

### User asks

> Which tomato variety should I grow considering weather, disease risk and expected market demand?

Selected Agents

- ✅ Weather Agent
- ✅ Crop Advisor Agent
- ✅ Plant Health Agent
- ✅ Market Agent

Skipped

- Economics Agent

Every workflow is dynamically generated based on the user's request.

---

# 📚 Knowledge Sources

AgroCrab AI is designed to use trusted agricultural resources rather than relying solely on language model memory.

Current and planned knowledge sources include:

- FAO Publications
- CGIAR Research
- CABI Knowledge Base
- USDA Agricultural Resources
- National Agricultural Extension Manuals
- PlantVillage Knowledge
- Government Agricultural Documents
- Local Agricultural Best Practices

These resources form the foundation of the Retrieval-Augmented Generation (RAG) pipeline.

---

# 🔒 Reliability

AgroCrab AI emphasizes dependable AI responses through:

- Structured Pydantic outputs
- Strong type safety
- JSON validation
- Retry logic
- Error handling
- Centralized logging
- Modular architecture
- Domain-specialized reasoning

The goal is to produce responses that are more reliable and easier to maintain than a traditional single-prompt chatbot.

---

# 🖥 Example Usage

```python
from workflow.workflow import AgroCrabWorkflow

workflow = AgroCrabWorkflow()

result = workflow.run(
    "Should I plant rice in Kaduna this July?"
)

print(result)
```

The returned object contains:

- Coordinator decision
- Execution plan
- Specialist outputs
- Structured workflow result

This makes AgroCrab AI suitable for future web applications, APIs, mobile apps, dashboards, and agricultural decision-support systems.

---

# 🧪 Testing

AgroCrab AI is developed using an incremental, test-driven workflow.

Every sprint introduces new capabilities while ensuring that previously implemented functionality continues to work correctly.

Run all tests:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

Run a single test:

```bash
pytest tests/test_workflow.py
```

Run all coordinator tests:

```bash
pytest tests/test_coordinator.py
```

Run all agent tests:

```bash
pytest tests/
```

---

# 📊 Current Development Progress

## ✅ Sprint 1 — Multi-Agent Foundation

Completed

- Coordinator Agent
- Base Agent abstraction
- Weather Agent
- Crop Advisor Agent
- Structured outputs
- Response parser
- Logging
- Configuration
- Shared models

---

## ✅ Sprint 2 — Intelligent Orchestration

Completed

- Execution planning
- Orchestrator
- Workflow models
- Workflow pipeline
- Dynamic specialist selection
- Coordinator improvements

---

## ✅ Sprint 3 — Domain Expansion

Completed

- Plant Health Agent
- Farm Economics Agent
- Market Intelligence Agent
- Improved workflow routing
- Better execution models
- Scalable architecture

---

## 🚧 Sprint 3.5 — RAG Foundation

In Progress

Current work includes:

- Knowledge repository
- Agricultural document collection
- Retrieval architecture
- Chunking pipeline
- Embedding pipeline
- Prompt augmentation
- Vector database integration

---

## 🚀 Sprint 4 — Agent Memory & Tools

Planned

Upcoming features:

- Persistent conversation memory
- Tool calling
- Search tools
- Calculator tools
- Weather APIs
- Better planning using retrieved knowledge
- Long-term conversation context

---

## 🌍 Sprint 5 — MCP Integration

Planned

Future integrations include:

- Model Context Protocol (MCP)
- Filesystem access
- Database access
- External APIs
- Enterprise integrations
- Autonomous tool discovery

---

# 📈 Why This Architecture?

Most AI chatbots rely on a single prompt.

AgroCrab AI instead follows an agent-oriented architecture where intelligence is distributed across multiple specialists.

This provides several advantages:

- Better reasoning
- Lower hallucination rates
- Easier debugging
- Better scalability
- Modular development
- Independent testing
- Easier maintenance

As more specialist agents are added, the Coordinator simply selects the most relevant ones without changing the overall architecture.

---

# 🌍 Real-World Applications

AgroCrab AI is designed to support a wide range of agricultural use cases, including:

- Crop selection
- Seasonal planning
- Pest management
- Disease diagnosis
- Farm budgeting
- Fertilizer recommendations
- Climate adaptation
- Market forecasting
- Extension services
- Agricultural education

The architecture is intentionally flexible so that new capabilities can be added with minimal changes.

---

# 🛠 Technology Stack

### AI

- Google Gemini
- Prompt Engineering
- Structured Outputs
- Multi-Agent Systems

### Backend

- Python 3.12+
- Pydantic
- Dataclasses
- Logging

### Retrieval

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Embeddings
- Vector Database (planned)

### Future Integrations

- MCP
- Tool Calling
- Persistent Memory
- Agricultural APIs
- Weather APIs

---

# 🗺 Roadmap

## Near-Term Goals

- Complete RAG pipeline
- Integrate trusted agricultural knowledge
- Add persistent memory
- Add external tools
- Improve planning accuracy

---

## Medium-Term Goals

- Web application
- REST API
- Mobile interface
- Farmer dashboard
- Offline document indexing

---

## Long-Term Vision

AgroCrab AI aims to become an intelligent agricultural assistant capable of combining:

- trusted agricultural knowledge,
- autonomous planning,
- specialized AI agents,
- persistent memory,
- real-time tools,
- and external data sources

to deliver reliable, explainable, and actionable recommendations for farmers worldwide.

---

# 🏆 Google × Kaggle AI Agent Vibe Coding Challenge

AgroCrab AI was created for the **Google × Kaggle AI Agent Vibe Coding Challenge**, demonstrating a modern approach to building AI agents with Google's Gemini models.

The project emphasizes:

- ✅ Multi-agent reasoning
- ✅ Dynamic orchestration
- ✅ Structured outputs
- ✅ Modular architecture
- ✅ Retrieval-Augmented Generation
- ✅ Extensible design for tools and memory
- ✅ Future MCP compatibility

Rather than acting as a simple chatbot, AgroCrab AI is evolving into a collaborative team of AI specialists capable of solving complex agricultural problems.

---

# 🤝 Contributing

Contributions are welcome.

If you'd like to improve AgroCrab AI:

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Add or update tests.
5. Submit a pull request.

Please follow the existing project structure and coding conventions to keep the architecture clean and maintainable.

---

# 📄 License

This project is licensed under the MIT License.

You are free to use, modify, and distribute this software in accordance with the terms of the license.

---

# 🙏 Acknowledgements

Special thanks to:

- Google Gemini
- Kaggle
- The Google × Kaggle AI Agent Vibe Coding Challenge
- The open-source Python community
- Agricultural researchers and organizations whose publications support the future RAG knowledge base

---

<div align="center">

## 🌾 AgroCrab AI

### Intelligent Agricultural Decision Support Through Multi-Agent AI

**Built with ❤️ using Google Gemini**

If you find this project useful, consider giving it a ⭐ and following its development as it grows into a production-ready agricultural AI platform.

</div>