# 🚀 AI Recruiter System
### Intelligent Candidate Ranking using AI, FAISS & Semantic Search

## 📌 Overview

AI Recruiter System is an AI-powered candidate ranking platform that helps recruiters quickly identify the most suitable candidates for a job description.

Instead of relying only on keyword matching, the system converts candidate profiles and job descriptions into vector representations and performs fast similarity search using FAISS. This enables efficient ranking of candidates from a large dataset while maintaining low response time.

This project was developed for the **Redrob AI Hackathon – Track 2 (Data & AI)**.

---

# 🎯 Problem Statement

Recruiters often spend hours manually screening thousands of resumes.

Traditional Applicant Tracking Systems (ATS) mostly rely on keyword matching, which often:

- Misses relevant candidates
- Produces inaccurate rankings
- Becomes slow on large datasets

Our solution automates candidate ranking using AI-powered semantic similarity and efficient vector search.

---

# 💡 Solution

The AI Recruiter System performs the following steps:

1. Load candidate dataset
2. Process candidate information
3. Generate embeddings
4. Store embeddings
5. Build a FAISS Index
6. Convert Job Description into embedding
7. Perform similarity search
8. Rank candidates
9. Export Top Candidates into CSV

---

# 🏗️ Project Architecture

```
Job Description
       │
       ▼
Embedding Generator
       │
       ▼
Job Embedding
       │
       ▼
      FAISS
Similarity Search
       │
       ▼
Top Candidate Selection
       │
       ▼
Ranking Engine
       │
       ▼
output.csv
```

---

# 📂 Project Structure

```
ai-recruiter-system/
│
├── app.py
│
├── embeddings/
│   ├── embedder.py
│   ├── build_embeddings.py
│   ├── candidate_embeddings.npy
│   └── candidate_ids.npy
│
├── ranking/
│   ├── faiss_index.py
│   ├── ranker.py
│   ├── scorer.py
│   └── export_results.py
│
├── parsers/
│   ├── job_parser.py
│   └── __init__.py
│
├── utils/
│   ├── candidate_loader.py
│   ├── candidate_processor.py
│   ├── candidate_text_builder.py
│   └── data_loader.py
│
├── requirements.txt
├── output.csv
└── README.md
```

---

# ⚙️ Tech Stack

- Python
- NumPy
- Pandas
- FAISS
- Streamlit
- Scikit-Learn

---

# 🚀 Features

✅ AI-based candidate ranking

✅ Fast FAISS similarity search

✅ Efficient handling of large datasets

✅ Modular architecture

✅ Export ranked candidates to CSV

✅ Offline processing

---

# 🔄 Workflow

```
Candidate Dataset
        │
        ▼
Text Processing
        │
        ▼
Embedding Generation
        │
        ▼
FAISS Index
        │
        ▼
Job Description
        │
        ▼
Embedding
        │
        ▼
Similarity Search
        │
        ▼
Candidate Ranking
        │
        ▼
CSV Output
```

---

# 📊 Output

The system generates:

```
output.csv
```

Each record contains:

- Candidate ID
- Rank
- Score
- Reasoning

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/kavithasivagolunthu-creator/ai-recruiter-system.git
```

Move into the project

```bash
cd ai-recruiter-system
```

Create virtual environment

```bash
python -m venv venv
```

Activate

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

Generate embeddings

```bash
python -m embeddings.build_embeddings
```

Generate ranked output

```bash
python -m ranking.export_results
```

Run Streamlit App

```bash
streamlit run app.py
```

---

# 📈 Future Improvements

- Transformer-based semantic embeddings
- Resume PDF parsing
- LLM-powered candidate reasoning
- Skill gap analysis
- Recruiter dashboard
- Real-time recommendation engine
- Cloud deployment

---

# 👨‍💻 Team

**Kavitha Sivagolunthu**

AI Recruiter System

Redrob AI Hackathon 2026

---

# 📄 License

This project is developed for educational and hackathon purposes.