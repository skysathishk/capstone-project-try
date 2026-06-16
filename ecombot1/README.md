# ecombot1

Capstone scaffold aligned with the recommended production structure.

## Current Status

- ✅ Basic support agent with tools & session memory
- ✅ Retrieval-backed knowledge helper (RAG)
- ✅ Routing utilities for fast/deep model paths
- ✅ FastMCP-style order and inventory wrappers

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
   ```

6. Run the agent:
   ```bash
   python -m src.main
   ```

> **Note:** `venv/` is git-ignored. Re-run steps 2–4 after cloning.

## ADK Web

Start ADK and open ecombot1:

```bash
python -m google.adk.cli web --port 8001 .
# Then visit: http://127.0.0.1:8001/dev-ui/?app=ecombot1
```

Type `q` to exit.