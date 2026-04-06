from fastapi import FastAPI
from services import get_recommendation

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Fashion API Running"}

@app.get("/recommend")
def recommend_api(query: str, style: str = "both"):
    results = get_recommendation(query, style)
    return {"results": results}