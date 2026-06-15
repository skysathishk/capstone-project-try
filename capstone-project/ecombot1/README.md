# ecombot1

Capstone scaffold aligned with the recommended production structure.

## Current Status

- ✅ Basic support agent
- ✅ Tools + session memory helpers
- ✅ Retrieval-backed knowledge helper
- ✅ Routing utilities for fast/deep model paths
- ✅ FastMCP-style order and inventory wrappers

## Quick start

1. Create and activate a virtual environment.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Configure environment:

   `cp .env.example .env`

   Then set `OPENROUTER_API_KEY` in `.env`.

4. Run integrated local REPL:

   `python -m src.main`

5. Run tests:

   `pytest -q`

## ADK Web

Use this from project root:

`python -m google.adk.cli web --port 8001 .`

If ADK opens on the default landing/README view, open this URL directly:

http://127.0.0.1:8001/dev-ui/?app=ecombot1

Or run the helper script to start ADK and open ecombot1 directly:

./scripts/run_adk_web.sh

Type `q` to exit.
