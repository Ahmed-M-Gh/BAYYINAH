# Islamic RAG AI Backend

Backend service powering the Islamic Q&A system using **Retrieval-Augmented Generation (RAG)**. It exposes dedicated endpoints for **General Questions** and a **Specialized Questions** collection split into six Islamic domains.

## API Design

### General Endpoint
* `POST /api/v1/general/ask`
  * **Purpose:** Returns clear, concise, easy-to-follow answers tailored for the general public.
  * **Retrieval Strategy:** Uses simplified/curated general knowledge sources and prompts tuned for clarity over exhaustive detail.

### Specialized Questions Collection
* `POST /api/v1/special/aqeedah` — Grounded in Ahlus-Sunnah wal-Jama'ah (Salafi methodology).
* `POST /api/v1/special/tafsir` — Retrieves across multiple Tafsir works by various scholars.
* `POST /api/v1/special/hadith` — Scoped initially to authentic (Sahih) hadith collections.
* `POST /api/v1/special/seerah-prophet` — Scoped to Prophet's Seerah sources.
* `POST /api/v1/special/companions` — Scoped to biographies of the Companions.
* `POST /api/v1/special/fiqh` — Retrieves and synthesizes rulings across the four Madhhabs.

## RAG Pipeline
1. **Ingestion & Chunking:** Clean Arabic/multilingual texts, preserve structural metadata (`domain`, `book`, `scholar`, `chapter`, `authenticity_grade`, `madhhab`), and split into semantically coherent chunks.
2. **Embeddings & Indexing:** Generate embeddings and store chunks with metadata filters in a Vector Database (supporting hybrid keyword + vector search for Arabic/Islamic terminology).
3. **Filtered Retrieval:** Query the index filtered by the requested endpoint's domain (and authenticity/madhhab tags where applicable).
4. **Grounded Generation & Citations:** Pass retrieved chunks to the LLM with strict system instructions to rely on provided context, state uncertainty when evidence is missing, and return structured citations.

## Project Structure (Suggested)
```text
ai-service/
├── app/
│   ├── api/
│   │   ├── routes/
│   │   │   ├── general.py
│   │   │   └── special.py
│   │   └── schemas.py
│   ├── rag/
│   │   ├── ingest.py
│   │   ├── retriever.py
│   │   ├── generator.py
│   │   └── prompts/
│   └── config.py
├── data/
│   └── raw/
├── tests/
└── README.md
```

## Key Technical Risks & Mitigations

- Cross-Domain Overlap: Questions in fiqh or aqeedah often reference hadith or tafsir. Support cross-collection fallback or multi-hop retrieval while keeping primary citations aligned with the selected endpoint.

-Arabic Retrieval Quality: Standard embeddings can struggle with diacritics, morphological variations, and classical phrasing. Use Arabic-capable embedding models and hybrid search (BM25 + dense vectors).

-Hallucination / Unsupported Rulings: Require context grounding and explicit fallback responses when retrieved passages do not answer the query.