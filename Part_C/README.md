# DocuMind — Document Q&A Chatbot (RAG)

## Part C: Mini Project — Week 2 AI & LLM Engineering

DocuMind is a Retrieval-Augmented Generation (RAG) chatbot that answers questions from uploaded PDF documents. It retrieves relevant document passages, provides them as context to an LLM, and generates answers with source citations.

The chatbot is designed to answer document-based questions accurately and avoid generating unsupported answers when information is unavailable.

## Features

- Upload and process PDF documents
- Extract text page by page
- Split document text into overlapping chunks
- Generate semantic embeddings using Sentence Transformers
- Store embeddings in ChromaDB
- Retrieve relevant passages using semantic similarity
- Generate answers using the Gemini API
- Display source document and page citations
- Return a fixed fallback response for out-of-scope questions
- Streamlit-based chat interface

## Architecture

PDF Upload → Text Extraction → Chunking → Embedding Generation → ChromaDB Vector Store → Semantic Retrieval → LLM Context Prompt → Grounded Answer with Citations

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| PDF Extraction | PyPDF |
| Embedding Model | Sentence Transformers |
| Embedding Model Name | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| LLM | Google Gemini API |
| Similarity Search | Cosine Similarity |

## Sample Policy Documents

DocuMind was tested using two fictional policy documents created for demonstration and evaluation.

### Document 1: Employee Leave & Attendance Policy

**Organization:** Northstar Services  
**Version:** 1.0  
**Effective Date:** January 1, 2026

#### Purpose and Scope
Defines leave and attendance rules for full-time employees after their first 30 calendar days of employment.

#### Annual Leave
- Employees receive 18 working days of paid annual leave per calendar year.
- Leave is credited monthly at 1.5 days.
- Requests must be submitted at least 5 working days in advance.
- Manager approval is required before leave begins.
- Up to 5 unused days may be carried forward.
- Carried-forward leave expires on March 31 of the following year.

#### Sick Leave
- Employees receive 10 working days of paid sick leave per calendar year.
- Sick leave cannot be carried forward.
- A medical certificate is required for illness exceeding 2 consecutive working days.
- Employees should notify their manager before their scheduled start time.

#### Working Hours
- Working days: Monday to Friday
- Start time: 9:30 AM
- End time: 6:00 PM
- Lunch break: 1 hour

Employees arriving more than 10 minutes late without approval are marked late. Three late arrivals in one calendar month trigger a manager discussion.

#### Emergency Leave
- Employees may request up to 2 paid emergency leave days per year.
- Requests may be made through phone, email, or the HR portal.
- The HR portal record must be completed within 2 working days after returning.

#### Records and Approval
Managers approve leave requests based on staffing requirements. HR maintains attendance records and leave balances.

Employees may request copies of their records with 5 working days' notice.

---

### Document 2: Information Security & Data Handling Policy

**Organization:** BluePeak Analytics  
**Version:** 1.0  
**Effective Date:** January 1, 2026

#### Data Classification

| Classification | Description |
|---|---|
| Public | May be shared externally after routine review |
| Internal | Intended for business use and authorized colleagues or partners |
| Confidential | Customer records, employee information, financial details, credentials, and unpublished business plans |
| Restricted | Authentication secrets, regulated personal information, and security incident records |

Confidential data is limited to users with an approved business need. Restricted data requires explicit authorization from the Data Owner and Security Team.

#### Access Control
- Users must have individual accounts.
- Sharing passwords or authentication tokens is prohibited.
- Access follows the principle of least privilege.
- Managers request access through the IT service desk.
- The Data Owner approves access to Confidential and Restricted data.
- Permissions must be reviewed every 6 months.
- Access must be removed within 1 working day after an employee leaves or changes roles.

#### Passwords and Authentication
- Multi-factor authentication must be enabled wherever supported.
- Passwords must be at least 14 characters long.
- Company passwords must not be reused on personal accounts.
- Credentials must not be stored in source code or plain-text notes.
- Approved secrets-management tools must be used for application credentials.

#### Data Storage and Sharing
- Confidential and Restricted data must be stored in company-approved encrypted systems.
- Company data must not be uploaded to unapproved public AI tools or personal cloud accounts.
- External sharing of Confidential data requires written Data Owner approval.
- Portable devices containing Confidential data must use full-disk encryption and automatic screen locking.

#### Data Retention
- Routine project files must be retained for 24 months after project closure unless another approved schedule applies.
- Customer records follow the applicable customer agreement.
- Data must be deleted when its approved retention period expires.
- Backup copies expire according to the system's backup cycle.

#### Security Incident Reporting
Suspected data loss, accidental disclosure, malware infection, or unauthorized access must be reported to:

**security@bluepeak.example**

Incidents must be reported within 1 hour of discovery.

Employees must preserve relevant evidence, avoid deleting logs, and refrain from conducting unauthorized investigations.

#### Exceptions and Policy Review
- Exceptions require written business justification.
- Data Owner and Security Team approval are required.
- Each exception must have a defined expiry date.
- The policy is reviewed annually.

> Both policy documents are fictional samples created for RAG testing and are not official policies or legal advice.

## RAG Evaluation and Test Results

The chatbot was evaluated using four answerable questions and one question outside the uploaded documents.

| Test | User Question | Expected / Observed Answer | Result |
|---|---|---|---|
| 1 | What key policies, rules, requirements, or conditions are stated? | Summarizes data classification, access control, authentication, data sharing, retention, incident reporting, exceptions, and review requirements. | Answered with citations |
| 2 | What is security incident reporting? | Suspected data loss, accidental disclosure, malware infection, or unauthorized access must be reported to security@bluepeak.example within 1 hour. Employees must preserve evidence and avoid deleting logs or conducting unauthorized investigations. | Answered with citations |
| 3 | What is the total annual leave available for an employee? | Employees receive 18 working days of paid annual leave per calendar year. | Answered with citations |
| 4 | Total working hours for an employee? | Monday to Friday, 9:30 AM to 6:00 PM, with a 1-hour lunch break. | Answered with citations |
| 5 | Teach me about Agentic AI. | I don't know based on the provided documents. | Correct fallback |

## Grounded Response and Citation Handling

The chatbot retrieves relevant passages from the uploaded documents and uses them as context for the LLM.

Answers include source citations containing the document name and page number, allowing users to inspect the retrieved evidence.

For questions that cannot be answered from the uploaded documents, the chatbot returns the following fixed response:

`I don't know based on the provided documents.`

This helps reduce unsupported answers and keeps the chatbot focused on the available document knowledge.

## Conclusion

DocuMind demonstrates a basic RAG pipeline that combines PDF processing, semantic retrieval, vector storage, LLM-based answer generation, and citation-based responses.

The project illustrates how a knowledge-based chatbot can answer questions from private or domain-specific documents while using retrieval context to improve answer grounding.

## Future Improvements

- Add hybrid search using keyword and vector retrieval
- Implement a cross-encoder re-ranker
- Improve table and scanned PDF extraction
- Add document-level metadata filtering
- Evaluate retrieval quality using RAGAS metrics
- Improve answer faithfulness and citation verification
- Support multiple document collections

