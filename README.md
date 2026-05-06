# Graduation-project
# 🎓 Career Path Bot (AI Graduation Project)

An AI-powered career guidance system that helps users discover suitable career paths based on their skills, interests, and input text. The system also recommends real job opportunities and learning resources.

---

## 🚀 Project Overview

This project uses Natural Language Processing (NLP) and Machine Learning to analyze user input and match it with the most relevant career paths. It also enhances recommendations by fetching real-time:

- 💼 Job opportunities (via Adzuna API)
- 🎓 Online courses (via YouTube API)

---

## 🧠 Key Features

- AI-based career prediction using sentence embeddings
- Semantic similarity matching
- Real-time job recommendations
- YouTube course recommendations
- Interactive chatbot-style UI using Streamlit
- FastAPI backend for model serving

---

## 🛠️ Technologies Used

- Python 🐍
- FastAPI ⚡
- Streamlit 🎨
- SentenceTransformers 🤖
- Scikit-learn 📊
- Pandas & NumPy 📁
- Joblib
- Adzuna API 💼
- YouTube Data API 🎥

---

## 📁 Project Structure
├── app.py # Streamlit frontend
├── api.py # FastAPI backend
├── model.ipynb # Model training notebook
├── career_data.csv # Dataset
├── career_data.joblib # Processed dataset
├── career_embeddings.joblib
├── requirements.txt
└── README.md


---

## ⚙️ How It Works

1. User enters skills or interests
2. Sentence transformer converts text into embeddings
3. Cosine similarity matches best career paths
4. System fetches:
   - Related job postings
   - Recommended YouTube courses
5. Results are displayed in chat format

---

## ▶️ How to Run the Project

### 1. Install dependencies
```bash
pip install -r requirements.txt
uvicorn api:app --reload
streamlit run app.py
```


## 👩‍💻 Author
Hager Muhammed
AI Engineer | Computer Science Graduate
Passionate about AI, NLP, and intelligent systems.
