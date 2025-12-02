from fastapi import FastAPI
from src.search_engine import SemanticSearchEngine

app = FastAPI()

engine = SemanticSearchEngine(
    index_path="data/review_index.faiss",
    df_path="data/reviews_clean.parquet",
    model_name="sentence-transformers/all-mpnet-base-v2"
)

@app.get("/")
def home():
    return {"message": "Semantic Search API is running"}

@app.get("/search")
def search_api(query: str, k: int = 5):
    return engine.search(query, k)
