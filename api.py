
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
import requests

app = FastAPI(title="Career path bot API")

# 1) Load dataset + precomputed embeddings
df = joblib.load("career_data.joblib")              # DataFrame
career_embeddings = joblib.load("career_embeddings.joblib")  # numpy array

# Load same model used for training
model = SentenceTransformer("all-MiniLM-L6-v2")

class UserInput(BaseModel):
    text: str

#-----------------------------------------------------------------------------------------------------
# Job & YouTube API keys
ADZUNA_APP_ID = "bfab67a3"
ADZUNA_APP_KEY = "805169fdd3f15af684ad604591c74e4b"
YOUTUBE_API_KEY = "AIzaSyAalS_2PMZAIrIaKP2CR_G7yZ7pJysUhVw"

def find_jobs_and_courses(skill):

    # 1-get Jobs from Adzuna
    ADZUNA_API_URL = "https://api.adzuna.com/v1/api/jobs/us/search/1"
    jobs_params = {
        "app_id": ADZUNA_APP_ID,
        "app_key": ADZUNA_APP_KEY,
        "what": skill,
        "results_per_page": 3
    }

    jobs_response = requests.get(ADZUNA_API_URL, params=jobs_params)
    jobs_data = jobs_response.json()

    jobs_list = []
    for job in jobs_data.get("results", []):
        jobs_list.append({
            "title": job.get("title", "N/A"),
            "company": job.get("company", {}).get("display_name", "N/A"),
            "location": job.get("location", {}).get("display_name", "N/A"),
            "url": job.get("redirect_url", "")
        })

    # 2- get YouTube courses
    youtube_url = "https://www.googleapis.com/youtube/v3/search"
    youtube_params = {
        "part": "snippet",
        "q": f"{skill} tutorial course",
        "type": "video",
        "maxResults": 3,
        "key": YOUTUBE_API_KEY
    }

    youtube_response = requests.get(youtube_url, params=youtube_params)
    youtube_data = youtube_response.json()

    courses_list = []
    for item in youtube_data.get("items", []):
        courses_list.append({
            "title": item["snippet"]["title"],
            "channel": item["snippet"]["channelTitle"],
            "thumbnail": item["snippet"]["thumbnails"]["default"]["url"],
            "url": "https://www.youtube.com/watch?v=" + item["id"]["videoId"]
        })

    return {"jobs": jobs_list, "courses": courses_list}

#--------------------------------------------------------------------------------------------------------
# similarity function
def get_top_matches(user_input, top_k=3):
    user_emb = model.encode([user_input])
    
    similarity = cosine_similarity(user_emb, career_embeddings)[0]
    
    top_idx = similarity.argsort()[-top_k:][::-1]
    
    return top_idx, similarity[top_idx]

# API endpoints
@app.get("/")
def home():
    return {"message": "Career path bot API is running!"}

# Predict careers based on user input
@app.post("/predict/")
def predict_careers(user_input: UserInput):
    
    text = user_input.text
    idx, scores = get_top_matches(text ,top_k=3)
    results = df.iloc[idx][["Title", "Description"]]
    

    # Get real jobs + courses for each predicted job
    all_jobs_courses = []
    for _, row in results.iterrows():
        job_title = row["Title"]
        jobs_courses = find_jobs_and_courses(job_title)
        all_jobs_courses.append({
            "predicted_job": job_title,
            "real_jobs": jobs_courses["jobs"],
            "courses": jobs_courses["courses"]
        })
    
    # Return response
    return {
        "input": text,
        "matches": [
            {"title": row["Title"], "description": row["Description"]}
            for _, row in results.iterrows()
        ],
        "jobs_courses_for_matches": all_jobs_courses
    }
