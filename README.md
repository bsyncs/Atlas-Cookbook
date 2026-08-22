# 🧠 Atlas by Brainsync: Developer Cookbook

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://python.org)
[![SDK](https://img.shields.io/badge/SDK-atlas--mem-success.svg)](https://pypi.org/project/atlas-mem/)
[![Docs](https://img.shields.io/badge/Docs-Atlas_API-orange.svg)](https://atlas.bsyncs.com/docs)

Welcome to the **Atlas Developer Cookbook**. 

Traditional RAG (Retrieval-Augmented Generation) forces developers to manually orchestrate vector databases, chunking algorithms, and prompt bloat. **Atlas** replaces this with a production-ready, hybrid cognitive memory infrastructure designed for intelligent AI agents.

This cookbook contains interactive, copy-pasteable recipes demonstrating how to use the official `atlas-mem` Python SDK to give your LLMs long-term memory, multi-hop reasoning, and scalable context.

---

## ⚡ The Atlas Difference

Atlas mirrors human cognition by managing three distinct memory layers under the hood:
1. **Episodic Memory:** Time-stamped logs of interactions and facts.
2. **Semantic Memory:** An automated Knowledge Graph that maps relationships between entities, enabling multi-hop reasoning.
3. **Working Memory:** The leanest, most relevant context injected into your LLM prompt, managed via Ebbinghaus decay principles (fading unused facts while strengthening frequently accessed ones).

All of this complexity is abstracted into just two methods: `brain.add()` and `brain.search()`.

---

## 🚀 Quickstart (Time-to-First-Call: < 60s)

### 1. Clone the repository
```bash
git clone https://github.com/bsyncs/Atlas-Cookbook.git
cd atlas-cookbook
```

### 2. Install the official SDK
The `atlas-mem` package is a lightweight, zero-dependency SDK that interfaces directly with the Atlas REST API.
```bash
pip install -r requirements.txt
```

### 3. Authenticate
Rename the `.env.example` file to `.env` and paste your API key. You can generate a free API key from your [Brainsync Dashboard](https://atlas.bsyncs.com).
```env
ATLAS_API_KEY=sk_atlas_your_api_key_here
```

### 4. Run the Cookbook
Execute the demo script to watch Atlas instantly ingest, map, and retrieve complex data.
```bash
python demo_recipes.py
```

---

## 🍳 What's in the Cookbook?

When you run `demo_recipes.py`, it executes three core demonstrations:

### Recipe 1: Zero-Friction Episodic Memory
Shows how agents can remember distinct user preferences across isolated sessions without bloating the context window.
* **Under the hood:** `brain.add()` automatically handles semantic chunking and embedding storage.

### Recipe 2: Connecting the Dots (Multi-Hop Graph QA)
Demonstrates where standard Vector DBs fail. We feed the Brain disparate, fragmented facts (e.g., *A is connected to B*, *B is connected to C*). Atlas instantly infers that *A is connected to C*.
* **Under the hood:** Atlas extracts entities into a Neo4j semantic graph upon ingestion, querying it in parallel with vector data during retrieval.

### Recipe 3: Fleet-Wide Intelligence Resolution
Shows how a single solution learned by one agent can be instantly queried and utilized by another agent operating in the same namespace, creating a global "hive mind" for your application.
* **Under the hood:** `brain.search()` scores memories on four axes: Vector similarity, temporal Recency, access Frequency, and graph Association strength.

---

## 🏗 Code Example

Integrating Atlas into your existing LangChain, LlamaIndex, or custom LLM pipeline takes less than 10 lines of code:

```python
import os
from atlas_mem import Brain

# 1. Initialize 
brain = Brain(api_key=os.environ.get("ATLAS_API_KEY"))

# 2. Add memories (Zero manual chunking or vectorization needed)
brain.add("User prefers Python over Node.js.")
brain.add("User's primary cloud provider is AWS.")

# 3. Retrieve intelligent context for your LLM
context = brain.search("Write a deployment script for my app based on my preferences.")

print(context) 
# Passes perfect, lean context to your LLM generation layer
```

---

## 📚 Resources & Documentation

- **[Brainsync Dashboard](https://atlas.bsyncs.com)** - Generate API keys and monitor your AI's memory usage.
- **[Official Documentation](https://atlas.bsyncs.com/docs)** - Deep dive into API endpoints, namespace isolation, and memory pruning protocols.
- **[Enterprise Support](mailto:info@bsyncs.com)** - Contact our architecture team for custom cognitive memory deployments.

---
*Built with ❤️ by the team at [Brainsync](https://bsyncs.com).*
