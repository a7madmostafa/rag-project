# ✈️ AeroVista Airlines – Retrieval-Augmented Generation (RAG) Project

## 📌 Project Overview

This project demonstrates a complete **Retrieval-Augmented Generation (RAG)** system built around a fictional airline company called **AeroVista Airlines**.

The goal is to simulate a real-world customer support and information assistant that can:

* Understand user questions about flights, hotels, loyalty programs, baggage, and travel rules
* Retrieve relevant information from a structured and unstructured knowledge base
* Generate accurate, grounded answers using an LLM

This project is designed as a **learning-focused, production-style RAG pipeline**, showing best practices in:

* Knowledge base design
* Data ingestion
* Embedding and vector storage
* Context-aware question answering

---

## 🏢 Fake Company Context: AeroVista Airlines

AeroVista Airlines is an international passenger airline offering:

* Regional and international flights
* Multiple ticket classes (Economy → First)
* Baggage services
* Hotel partnerships and travel packages
* A loyalty program (VistaMiles)
* Airport and check-in services

All company information is **synthetically generated** and stored in a structured customer knowledge base used by the RAG system.

---

## 🗂 Knowledge Base Design

### 🎯 Design Goals

* Mimic a real airline customer knowledge repository
* Separate **unstructured content** (policies, descriptions) from **structured data** (routes, fares, members)
* Enable semantic search over both Markdown and CSV sources

### 📁 Folder Structure

The knowledge base is stored under:

```
airline_customer_knowledge_base/
```

It includes:

* Markdown files for human-readable policies and explanations
* CSV files for large-scale, structured, queryable data

Examples:

* Company overview, terms, and services (Markdown)
* Flights, hotels, loyalty members, offers (CSV)

This structure allows different ingestion strategies per data type.

---

## ⚙️ Step 1: Knowledge Base Generation (`create_dummy_database.py`)

This script programmatically generates the **entire knowledge base**.

### What it does:

* Creates the full folder hierarchy
* Writes Markdown files for airline policies and services
* Generates large, realistic CSV datasets for:

  * Flights (routes, schedules, fares)
  * Hotels and rates
  * Loyalty members
  * Customer support data
  * Offers and travel rules

### Why this matters:

* Ensures **data scale and diversity** for meaningful RAG testing
* Avoids manual data creation
* Makes the project reproducible

Running the script results in a fully populated customer knowledge base ready for ingestion.

---

## 🔄 Step 2: Ingestion Pipeline (`ingest.py`)

The ingestion pipeline converts the raw knowledge base into a **vector database**.

### 🔹 Document Loading

Two content types are handled:

#### 1. Markdown Documents

* Loaded using `DirectoryLoader` + `TextLoader`
* Metadata is added based on folder name (`doc_type`)

#### 2. CSV Documents (Semantic Transformation)

Instead of embedding raw rows, CSV data is **converted into meaningful natural language sentences**.

Examples:

* Flight data is merged (routes + schedules + fares) into complete flight descriptions
* Hotel data is merged with rates
* FAQs, members, and other CSVs are converted row-by-row

This improves retrieval quality and semantic relevance.

---

### 🔹 Chunking Strategy

* Markdown documents are chunked using `RecursiveCharacterTextSplitter`
* Structured CSV-derived documents are **not chunked** to preserve meaning

This hybrid approach prevents data fragmentation while keeping context sizes manageable.

---

### 🔹 Embeddings & Vector Store

* Embeddings model: `text-embedding-3-large`
* Vector database: **ChromaDB (persistent)**
* Old collections are deleted before re-ingestion to ensure consistency

The final result is a local vector store containing thousands of semantically rich embeddings.

---

## 🤖 Step 3: Question Answering (`answer.py`)

This script implements the **RAG querying layer**.

### 🔹 Retrieval

* Uses Chroma as a retriever
* Retrieves top **K = 10** relevant documents per query
* Supports multi-turn conversations by combining prior user questions

---

### 🔹 Prompting Strategy

A system prompt positions the model as:

* A knowledgeable AeroVista Airlines assistant
* Strictly grounded in retrieved context
* Honest when information is missing

Retrieved documents are injected directly into the prompt as context.

---

### 🔹 Generation

* Model: `gpt-4.1-nano`
* Temperature: `0` (deterministic, factual responses)
* Conversation history is preserved and trimmed for efficiency

The assistant responds with customer-friendly, grounded answers.

---

## 🧠 RAG Flow Summary

```
User Question
     │
     ▼
Combined Question (current + history)
     │
     ▼
Retriever (ChromaDB)
     │   └─ Top K semantic matches
     ▼
Retrieved Documents (Context)
     │
     ▼
System Prompt + Context Injection
     │
     ▼
LLM (gpt-4.1-nano)
     │
     ▼
Grounded Answer
     │
     ▼
Conversation History Update
```

This flow ensures that **every answer is grounded in retrieved knowledge**, not hallucinated.

---

## 🔁 Ingestion Pipeline Diagram

```
Raw Knowledge Base
(Markdown + CSV)
        │
        ▼
Document Loading
(MD Loader | CSV Reader)
        │
        ▼
Semantic Transformation
(CSV → Natural Language)
        │
        ▼
Document Objects
(with metadata)
        │
        ▼
Chunking Strategy
(MD chunked | CSV intact)
        │
        ▼
Embedding Model
(text-embedding-3-large)
        │
        ▼
Vector Store
(ChromaDB – persistent)
```

This pipeline allows **heterogeneous data sources** to coexist in a single semantic search space.

---

## ✅ Key Learning Outcomes

This project demonstrates:

* End-to-end RAG system design
* Knowledge base modeling for LLMs
* Structured data → semantic text transformation
* Chunking strategies for mixed data
* Practical use of LangChain + Chroma

---

## 🚀 Possible Extensions

* Add metadata-based filtering
* Implement citation highlighting in answers
* Add evaluation metrics (MRR, Recall@K)
* Expose the assistant via FastAPI or Streamlit
* Swap embedding or LLM providers

---

## 🧪 Intended Audience

* ML / AI engineers learning RAG
* Data scientists transitioning to LLM systems
* Anyone building real-world knowledge-grounded assistants

---

✈️ *This project is a complete, realistic example of how Retrieval-Augmented Generation works in practice.*
