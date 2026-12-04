# Bayyinah

An integrated mobile application built with **Flutter** and powered by a **RAG (Retrieval-Augmented Generation)** backend to answer Islamic questions grounded in curated sources, separating accessible answers for the general public from detailed scholarly responses.

## Project Overview & Goals
The system is designed for two main audiences:
1. **General Public:** Concise, clear, and easy-to-understand answers without heavy technical jargon or deep academic debate.
2. **Scholars, Students of Knowledge, and Researchers:** Structured, in-depth responses backed by categorized Islamic reference texts.

## High-Level Architecture
* **Flutter Client:** Sends user queries to backend REST endpoints and renders responses along with source citations.
* **RAG AI Service:** Retrieves relevant passages from a curated knowledge base and generates grounded answers to minimize unsupported claims or hallucinations.

## Question Categories & API Endpoints

### 1. General Questions
* **Single Endpoint** focused on clear, direct, and accessible answers for everyday users.

### 2. Specialized Questions Collection (`Special Questions` / `Scholarly`)
A dedicated collection of endpoints for deeper study across six tracks:
* **Aqeedah (`aqeedah`):** Grounded in the methodology of Ahlus-Sunnah wal-Jama'ah (Salafi manhaj).
* **Tafsir (`tafsir`):** Drawing from multiple tafsir books by various scholars.
* **Hadith (`hadith`):** Starting with authentic (Sahih) hadiths only.
* **Prophet's Seerah (`seerah-prophet`):** Focused on the biography of Prophet Muhammad (peace be upon him).
* **Companions' Biographies (`companions`):** Focused on the lives and accounts of the Sahabah.
* **Fiqh (`fiqh`):** Covering rulings and perspectives across the four Sunni schools of thought (Madhhabs).

## Getting Started
1. **Run the RAG Backend** and ensure embeddings/indexes for each domain collection are populated.
2. **Configure API Base URLs and Routes** inside the Flutter project.
3. **Run the Flutter App** on an emulator or physical device and test both general and specialized endpoints.

## Engineering Notes
* Return **source metadata** (book title, author/scholar, chapter/reference) in specialized endpoints so users can verify citations.
* Enforce **strict grounding/guardrails** so the model does not invent rulings or attributions when retrieved context is insufficient.

## License
This project is licensed for **personal and non-commercial use only**. Commercial use, redistribution for profit, or hosted commercial deployment is strictly prohibited without prior written permission. See the [LICENSE](LICENSE) file for full details.