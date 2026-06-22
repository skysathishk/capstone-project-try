# ecombot1

Capstone scaffold aligned with the recommended production structure.

## Current Status

- ✅ Support agent with tools, session memory, RAG, routing
- ✅ **Multi-agent architecture** (Orchestrator + Support + Sales agents)
- ✅ **Generative UI** (Chainlit with product cards, order cards, routing trace)
- ✅ **Voice interface** (STT, TTS, real-time pipeline, multi-language)
- ✅ **ReAct reasoning** (Sales Agent with collapsible reasoning panel)
- ✅ LangSmith observability & cost tracking
- ✅ PromptFoo evaluation suite (10+ test cases)
- ✅ Admin observability panel

## Quick Start

1. Install Python 3.14.5 (if not already installed):
   ```bash
   brew install python@3.14    # macOS via Homebrew
   # Or download from https://www.python.org/downloads/release/python-3145/
   ```

2. Create a virtual environment with Python 3.14.5:
   ```bash
   python3.14 -m venv venv
   source venv/bin/activate    # On Windows: venv\Scripts\activate
   ```

3. Verify Python version:
   ```bash
   python --version  # Should output Python 3.14.5
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Configure environment:
   ```bash
   cp .env.example .env
   # Set OPENROUTER_API_KEY in .env
   # Optionally set LANGSMITH_API_KEY for observability tracing
   ```

6. Run the CLI agent:
   ```bash
   python -m src.main
   ```

7. Run the web UI (Chainlit):
   ```bash
   chainlit run src/ui/chainlit_app.py
   ```
   Opens: **http://localhost:8000**

> **Note:** `venv/` is git-ignored. Re-run steps 2–4 after cloning.

---

## Architecture & Features

### Multi-Agent System
- **Orchestrator Agent**: Classifies intent and routes to Support or Sales
- **Support Agent**: Handles orders, cancellations, returns, complaints
- **Sales Agent**: Product discovery, recommendations, comparisons
- **Routing Trace**: Visible in UI showing agent selection and reasoning

### User Interface (Chainlit)
- **Chainlit Chat Interface**: Real-time streaming with rich components
- **Product Cards**: Structured product display with price, availability, specs
- **Order Cards**: Status pills, ETA, customer info, invoice links
- **RAG Source Tags**: Attribution for knowledge base answers
- **Agent Routing Trace**: Shows which agent handled the query and why
- **Reasoning Panels**: Collapsible step-by-step decision-making
- **Session Management**: Conversation history and context awareness

### Voice Support
- **Speech-to-Text**: `faster-whisper` for accurate transcription
- **Text-to-Speech**: Piper TTS for natural response synthesis
- **Real-time Pipeline**: Audio → STT → Agent → TTS → Audio
- **Multi-language Support**: English, Hindi, French (easily extensible)
- **Latency Tracking**: Monitor performance for voice interactions
- **Mic Button UI**: Record, transcribe, and display live in chat

### Intelligent Reasoning
- **Sales Agent Reasoning**: Identify budget → Filter → Compare → Recommend
- **Reflection on Rejection**: Adjust recommendations based on feedback
- **Collapsible Reasoning Panel**: Transparent, auditable decision-making
- **Step-by-step Traceability**: Shows thoughts, actions, observations, reflections

---

## Observability & Quality Assurance

### LangSmith Tracing

Enable LangSmith integration by setting `LANGSMITH_API_KEY` in `.env`:

```bash
export LANGSMITH_API_KEY=your_langsmith_api_key
export LANGSMITH_PROJECT=ecombot1
```

All sessions will now be traced to LangSmith with:
- Intent classification
- Agent routing decisions
- Tool calls with parameters
- Latency and token cost per call
- Full session cost tracking

### Cost Tracking

The agent now tracks token usage and cost per session:

```
+===============================================================+
| Session Summary                                              |
+===============================================================+
Session ID:      session-abc12345
Duration:        125.34s
Total Calls:     5
Input Tokens:    1250
Output Tokens:   340
Total Cost:      $0.0042
+===============================================================+
```

### PromptFoo Evaluation Suite

Run the comprehensive test suite with 10+ test cases:

```bash
python -m evals.run_tests
```

This evaluates:
- Order lookups & cancellations
- Product discovery & comparison
- RAG hallucination prevention
- Tool error handling
- Security (prompt injection)
- Multi-turn session state
- Inventory queries

Results are saved to `evals/test_results.json`.

### Admin Observability Panel

Access the HTML observability dashboard:

```python
from src.config.admin_panel import get_panel

panel = get_panel()
html = panel.render_html_dashboard()
```

Dashboard shows:
- Total sessions and aggregate cost
- Per-session cost breakdown
- Token usage metrics
- Cost efficiency trends

---

## ADK Web

Start ADK and open ecombot1:

```bash
python -m google.adk.cli web --port 8001 .
# Then visit: http://127.0.0.1:8001/dev-ui/?app=ecombot1
```

Type `q` to exit.