# Chickle Legal AI Tools 

**Developed by Mohamed Asif**  
B.Sc AI & ML Graduate

---

## 🔹 Overview

**Chickle** is a suite of AI-powered web applications designed to simplify complex legal work using advanced Natural Language Processing (NLP) models.  
Both tools are built with **Flask (Python)** for backend and **HTML, CSS, JS** for frontend.  
They use **nvidia/nemotron-3-ultra-550b-a55b:free** AI model for text understanding, analysis, and generation.

---

## ⚖️ Projects

### 1. [Chickle Legal Assist AI](https://chicklelegalassistai.netlify.app/)
> A chatbot that answers **legal questions**, explains **laws and clauses**, and helps **summarize legal concepts**.

**Key Features:**
- AI-powered legal reasoning.
- Handles general legal queries.
- Markdown-formatted output for clarity.
- Smooth chat UI built with JavaScript.
- Flask backend integration.

---
### [Another Project](https://github.com/SCMxASI/)
### 2. [Chickle Contract Analyzer & Creator](https://chicklelegalcontractanalyzer.netlify.app/)
> A web app to **analyze**, **summarize**, or **generate** legal contracts automatically.

**Key Features:**
- Upload & analyze legal PDFs (contracts, terms, agreements).
- AI-generated contract creation and suggestions.
- Markdown-enforced responses for clean readability.
- Built with Flask + nvidia/nemotron-3-ultra-550b-a55b:free + pdfplumber.

---

## 🧠 Tech Stack

| Component | Description |
|------------|-------------|
| **Frontend** | HTML, CSS, JavaScript |
| **Backend** | Flask (Python) |
| **AI Model** | nvidia/nemotron-3-ultra-550b-a55b:free |
| **PDF Parsing** | pdfplumber |
| **Hosting** | Netlify (Frontend), Render for Backend |

---

## Evaluation (CUAD Benchmark)

Tested Chickle AI on **9 contracts** from the CUAD dataset (8 randomly sampled + 1 positive `Termination for Convenience` case) across 3 extraction tasks: **Parties**, **Governing Law**, and **Termination for Convenience**.

| Clause | Passed | Notes |
|---|---|---|
| Termination for Convenience | 9 / 9 | Caught both `No` cases and the `Yes` case (with Section 18 quote) |
| Parties | 8 / 9 | 1 partial (`ONEMAIN` listed additional signatories beyond the CSV snippet) |
| Governing Law | 7 / 7 labeled | 2 blank/unlabeled rows in `master_clauses.csv` (`Not found` returned) |
| **Total (labeled checks)** | **24 / 25 (96.0%)** | 27 total checks including the 2 unlabeled governing-law rows |

*Evaluation also caught and fixed a filename-collision attribution bug (`EX-10.6` vs. `EX-10.8`) and CSV quoting issues in the initial run.*

---

## 🧩 Project Links

- 🔗 [Chickle Legal Assist AI](https://chicklelegalassistai.netlify.app/)
- 🔗 [Chickle Contract Analyzer & Creator](https://chicklelegalcontractanalyzer.netlify.app/)

---

## 👨‍💻 Developer Info

**Developer:** Mohamed Asif  
**Portfolio:** [https://mdasif-portfolio.netlify.app](https://mdasif-portfolio.netlify.app)  
**Field:** Artificial Intelligence & Machine Learning

---

> “Automating legal intelligence — one contract at a time.”





