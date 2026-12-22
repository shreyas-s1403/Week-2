# Week 2 Assessment — Part B: RAG & Knowledge-Based AI

This folder contains solutions for Part B:
- **B1:** Semantic search from scratch using sentence embeddings and NumPy cosine similarity.
- **B2:** Fixed-size text chunking with overlap and chunk-count calculations.
- **B3:** RAG chatbot troubleshooting analysis and RAGAS evaluation metrics.

## Folder structure

```text
Part_B/
├── README.md
├── b1_semantic_search.py
├── b2_chunking.py
└── b3_rag_analysis.py
```

## Requirements

Python 3.10 or later, NumPy, and Sentence Transformers.

## Installation (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install numpy sentence-transformers
```

If PowerShell activation is blocked, use Command Prompt:
```cmd
.venv\Scripts\activate.bat
```

The model `all-MiniLM-L6-v2` may download automatically on the first B1 run. Internet access is needed for the initial download unless the model is already cached.

## Task B1 — Semantic Search from Scratch

### Objective
Embed the eight assessment sentences, implement cosine similarity using NumPy, and return the top three matching sentences for each given query.

### Run
```bash
python b1_semantic_search.py
```

### How it works
1. Loads `all-MiniLM-L6-v2`, a sentence embedding model.
2. Creates embeddings for the eight supplied sentences once.
3. Converts each user query into an embedding.
4. Calculates cosine similarity between the query vector and every sentence vector.
5. Sorts scores in descending order and returns the top `k` results.

Cosine similarity is `dot(a, b) / (norm(a) * norm(b))`. A value near 1 indicates similar vector directions, near 0 indicates perpendicular directions, and near -1 indicates opposite directions. Similarity is undefined for a zero vector, so the function raises an error for that case.

Queries required by the assessment:
- `How do I get my money back?`
- `Is my data safe?`

Expected semantic matches: refund-related sentences for the first query; encryption, password storage, and two-factor authentication sentences for the second. Actual scores and exact ranking are generated at runtime and depend on the embedding model. Do not use invented scores as actual output.

## Task B2 — Chunking Experiment

### Objective
Write a pure-Python function that splits text into fixed-size character chunks with overlap. The final chunk can be shorter than the requested size.

### Run
```bash
python b2_chunking.py
```

### Function logic
- `size` is the maximum chunk length.
- `overlap` is the number of characters shared by adjacent chunks.
- The next chunk starts `size - overlap` characters after the previous start.
- Invalid values are rejected: size must be positive, overlap must be nonnegative and smaller than size.

### Formula
Let text length be `L`, chunk size `S`, overlap `O`:
- `step = S - O`
- `number_of_chunks = ceil(L / step)`

For 10,000 characters:

| Case | Size | Overlap | Step | Calculation | Chunks |
|---|---:|---:|---:|---|---:|
| A | 1000 | 0 | 1000 | ceil(10000 / 1000) | 10 |
| B | 1000 | 200 | 800 | ceil(10000 / 800) | 13 |
| C | 500 | 50 | 450 | ceil(10000 / 450) | 23 |

### Recursive or semantic splitting
Fixed-size chunking may cut sentences, paragraphs, or tables in the middle. Recursive splitting tries natural boundaries such as paragraphs and sentences before splitting into smaller units. Semantic splitting groups text according to topic or meaning changes. These approaches can preserve context better and improve retrieval quality for complex documents.

## Task B3 — Fix a Failing RAG Chatbot

| Problem | Likely cause | Fix |
|---|---|---|
| Confident but wrong leave-rule answers | Irrelevant/incomplete retrieval or LLM answering from general knowledge | Improve retrieval and enforce a grounded prompt that answers only from retrieved policy passages; abstain if evidence is missing |
| Mixing 2023 and 2025 policy versions | Missing version metadata or searching both versions together | Add version metadata to chunks and filter retrieval by the relevant/current version |
| Cannot answer about page-212 table | PDF extraction lost table structure or cell values | Use table-aware extraction/OCR, preserve rows and columns, and index the table with page metadata |

### RAGAS evaluation
- **Faithfulness:** checks whether answer claims are supported by retrieved context.
- **Answer Relevancy:** checks whether the answer addresses the question.
- **Context Precision:** checks whether retrieved chunks are relevant and ranked usefully.
- **Context Recall:** checks whether retrieval contains the information needed to answer.

Create test questions about leave rules, the 2023/2025 policy distinction, and the table on page 212. Compare these metrics before and after the fixes.

## Sample output / verification

B2 should print:
```text
size=1000, overlap=0: 10 chunks
size=1000, overlap=200: 13 chunks
size=500, overlap=50: 23 chunks
```

B1 prints the top three sentences and similarity scores for each query. Run it and record your actual terminal output in the submission.

## Submission checklist
- [ ] Run B1 and capture real output for both queries.
- [ ] Run B2 and verify 10, 13, and 23 chunks.
- [ ] Include B3 analysis in the written answers or this README.
- [ ] Never commit API keys or secrets to Git.
