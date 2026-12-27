# HireSense AI – Intelligent Resume Analyzer & Career Assistant

An AI-powered resume analysis platform designed to help job seekers evaluate their resumes, identify skill gaps, explore suitable career opportunities, and receive personalized learning recommendations.

## 🚀 Features

- **Resume Upload:** Upload resumes in PDF format.
- **Resume Analysis:** Extract and analyze information from uploaded resumes.
- **Skill Matching:** Identify existing skills and missing skills.
- **Job Recommendations:** Discover suitable job roles based on resume skills.
- **Career Guidance:** Get personalized career recommendations.
- **Learning Suggestions:** Receive suggestions to improve missing skills.
- **PDF Reports:** Generate and download resume analysis reports.
- **Interactive Dashboard:** View analysis results through a user-friendly interface.

## 🛠️ Technologies Used

**Frontend**
- React.js
- Vite
- HTML
- CSS
- JavaScript

**Backend**
- Python
- FastAPI
- Streamlit

**Machine Learning & Data Processing**
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- PyPDF2

**Report Generation**
- ReportLab

## 📁 Project Structure

```text
HireSense-AI/
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── api.py
├── app.py
├── build_engine.py
├── engine.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Juveria-F/HireSense-AI.git
cd HireSense-AI
```

### 2. Set Up Python Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start FastAPI Backend

```bash
uvicorn api:app --reload
```

Backend documentation:

http://127.0.0.1:8000/docs

### 5. Start React Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the localhost URL displayed by Vite.

## 💡 Project Objective

The objective of HireSense AI is to simplify resume evaluation and career planning by combining machine learning, resume analysis, and intelligent skill-matching techniques in one platform.

## 👩‍💻 Developer

**Juveria Fatima**

BE – Computer Science and Engineering (Data Science)

GitHub: [Juveria-F](https://github.com/Juveria-F)

---

⭐ If you find this project interesting, consider giving it a star!
