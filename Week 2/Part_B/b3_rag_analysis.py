"""
Part B3: RAG troubleshooting

1. Confident but wrong leave-rule answers
Cause: retrieved context may be irrelevant/incomplete, or the LLM may answer
from general knowledge rather than the HR policy.
Fix: improve retrieval and use a grounded prompt that answers only from the
retrieved policy text; otherwise instruct the model to abstain.

2. Mixing 2023 and 2025 policy rules
Cause: missing/incorrect version metadata or retrieval across both versions.
Fix: add policy-version metadata to each chunk and filter by the relevant
or current policy version.

3. Cannot answer about a table on page 212
Cause: PDF extraction may lose table rows, columns, or cell values.
Fix: use table-aware extraction or OCR, preserve table structure, and index
the table with its page number.

RAGAS metrics:
- Faithfulness: whether answer claims are supported by retrieved context.
- Answer Relevancy: whether the answer addresses the question.
- Context Precision: whether retrieved chunks are relevant and well-ranked.
- Context Recall: whether retrieval contains the information needed to answer.

Evaluate with test questions about leave rules, both policy versions, and
the page-212 table. Compare metrics before and after the fixes.
"""
