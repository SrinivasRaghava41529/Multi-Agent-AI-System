# Multi-Agent-AI-System

AI decision-support system built with LangGraph. This project demonstrates complex agentic workflows, conditional routing, and real-time tool execution.

## Core Architecture
* **Master Router:** Classifies user intent and conditionally routes state to specialized sub-agents.
* **SQL Agent:** Translates natural language into SQLite queries and executes them against a local database.
* **RAG Agent:** Ingests unstructured PDFs, generates embeddings via HuggingFace, and performs semantic search using ChromaDB.
* **Forecasting Agent:** Utilizes Pandas to perform time-series analysis and project future metric trends.
* **Synthesis Agent:** Enforces strict Pydantic JSON schemas to output reliable, deterministic payloads for enterprise dashboards.
