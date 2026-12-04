# Islamic RAG AI Backend

Backend service powering the Islamic Q&A system using **Retrieval-Augmented Generation (RAG)**. It exposes dedicated endpoints for **General Questions** and a **Specialized Questions** collection split into six Islamic domains.

## API Design

* `POST /api/v0.1.0/health` - App information to test

## Project Structure (Suggested)
```text
AI System/
├── src/
│   ├── routes/
│   │   ├── __init__.py
│   │   └── BaseRoute.py
│   ├── main.py
│   └── config.py
├── .env
├── .env.example
├── python-version
├── pyproject.toml
└── README.md
```

## Key Technical Risks & Mitigations

- Cross-Domain Overlap: Questions in fiqh or aqeedah often reference hadith or tafsir. Support cross-collection fallback or multi-hop retrieval while keeping primary citations aligned with the selected endpoint.

-Arabic Retrieval Quality: Standard embeddings can struggle with diacritics, morphological variations, and classical phrasing. Use Arabic-capable embedding models and hybrid search (BM25 + dense vectors).

-Hallucination / Unsupported Rulings: Require context grounding and explicit fallback responses when retrieved passages do not answer the query.
