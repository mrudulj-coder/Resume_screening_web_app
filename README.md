# 🧠 AI-Powered Resume Screening Web App

An end-to-end **ML + Web application** that automatically screens and ranks resumes against a job description, providing **explainable matching results** for recruiters.

This project demonstrates how NLP-based machine learning models can be deployed in a real-world HR tech scenario with transparency and usability.

---

## 🚀 Features

- 📄 Upload **multiple resumes (PDFs)**
- 📝 Input **job description**
- 📊 Automatically **rank candidates** based on relevance
- 🔍 **Explainability**: shows *why* a resume matched (top contributing keywords)
- 🌐 Simple and clean **web interface**
- ⚡ Fast, CPU-only inference (no GPU required)

---

## 🧠 How It Works

1. Resume PDFs are parsed into plain text  
2. Job description and resumes are vectorized using **TF-IDF**
3. **Cosine similarity** is used to compute match scores
4. Top overlapping keywords are extracted to explain each score
5. Results are displayed in a ranked table via the web UI

---

## 🛠️ Tech Stack

### Backend
- FastAPI
- Python

### Machine Learning
- TF-IDF Vectorizer
- Cosine Similarity
- scikit-learn

### Frontend
- HTML + CSS (Jinja2 templates)

### Utilities
- pdfplumber (PDF text extraction)

---

## 📁 Project Structure

```bash
resume_screening_web_app/
│
├── app/
│ ├── init.py
│ ├── main.py # FastAPI entry point
│ ├── resume_parser.py # PDF text extraction logic
│ └── scorer.py # NLP scoring + explainability
│
├── templates/
│ ├── index.html # Upload page
│ └── results.html # Ranked results page
│
├── static/
│ └── style.css # UI styling
│
├── uploads/ # Temporary uploaded resumes
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ▶️ Running the App Locally

### 1️⃣ Create and activate virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Start the server
```bash
uvicorn app.main:app --reload
```

### 4️⃣ Open in browser
```bash
http://127.0.0.1:8000
```
---

## 📊 Example Output

```bash
[
  {
    "rank": 1,
    "candidate": "john_doe.pdf",
    "match_score_percent": 82.4,
    "top_matching_keywords": [
      "python",
      "machine learning",
      "sql",
      "data analysis"
    ]
  },
  {
    "rank": 2,
    "candidate": "alice_kumar.pdf",
    "match_score_percent": 74.9,
    "top_matching_keywords": [
      "pandas",
      "statistics",
      "numpy"
    ]
  },
  {
    "rank": 3,
    "candidate": "rahul_singh.pdf",
    "match_score_percent": 61.3,
    "top_matching_keywords": [
      "excel",
      "business analysis",
      "reporting"
    ]
  }
]
```

---

## 🧩 Explainability (Why This Resume Matched)

- Instead of acting as a black box, the system:
- Extracts top TF-IDF weighted terms
- Shows shared keywords between JD and resume
- Improves trust, transparency, and auditability
- This makes the model recruiter-friendly and defensible.

---

## 💡 Future Improvements

- Skill-based weighting (e.g., Python > Excel)
- Highlight keywords directly inside resume text
- Role-specific scoring profiles
- Authentication for recruiters
- Advanced embeddings (Sentence Transformers)

---

## 👤 Author

Built by Mrudul Jadhav
BTech Computer Science (AI & ML)
Interested in ML engineering, applied AI, and real-world systems

---

## 📜 License

This project is for educational and portfolio purposes.

---