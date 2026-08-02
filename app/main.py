from fastapi import FastAPI

app = FastAPI(title="Car RAG")

@app.get("/")
def home():
    return {
        "message": "Car RAG API Running"
    }