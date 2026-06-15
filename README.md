# google-adk

An AI-powered e-commerce bot capstone project built with Python and modern agent frameworks.

## Overview

This project implements an intelligent support agent (`ecombot1`) for e-commerce operations. It leverages AI agents, RAG (Retrieval-Augmented Generation), and MCP (Model Context Protocol) services to handle customer support, product queries, and order management.

## Project Structure

```
capstone-project/
└── ecombot1/
    ├── src/
    │   ├── agents/           # AI agent implementations
    │   ├── config/           # Configuration and routing logic
    │   ├── rag/              # RAG pipeline with product/FAQ data
    │   ├── services/         # MCP services for inventory & orders
    │   ├── tools/            # Order and product tools
    │   └── main.py          # Entry point
    ├── evals/               # Evaluation configurations
    ├── Dockerfile           # Docker setup
    └── requirements.txt     # Python dependencies
```

## Getting Started

### Prerequisites

- Python 3.8+
- Docker & Docker Compose (optional)

### Installation

```bash
cd capstone-project/ecombot1
pip install -r requirements.txt
```

### Configuration

Copy `.env.example` to `.env` and configure your environment variables:

```bash
cp .env.example .env
```

### Running the Project

```bash
python src/main.py
```

Or with Docker:

```bash
docker-compose up
```

## Features

- **AI Support Agent** - Intelligent customer support automation
- **RAG System** - Retrieval-augmented generation using product/FAQ data
- **MCP Services** - Inventory and order management integration
- **Routing Logic** - Smart request routing configuration
- **Comprehensive Tests** - Unit tests and smoke tests included
