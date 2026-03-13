from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os
import numpy as np
from data_loader import load_interview_questions
from embeddings import EmbeddingGenerator
from vector_store import VectorStore
from rag_pipeline import RAGPipeline

app = FastAPI(title="AI Interview Preparation Assistant", version="1.0.0")

# Initialize components
DATA_PATH = os.path.join(os.path.dirname(__file__), "../data/interview_questions.json")
questions = load_interview_questions(DATA_PATH)
embedder = EmbeddingGenerator()
vector_store = VectorStore(data_dir=os.path.dirname(__file__))

# Load and embed questions if not already done
if len(vector_store.search_questions(np.zeros(384), top_k=1)) == 0:
    print("Indexing data...")
    embeddings = embedder.generate_embeddings([q["question"] for q in questions])
    vector_store.add_questions(questions, embeddings)
    print("Indexing complete.")
    print(f"Successfully loaded {len(questions)} questions!")

# RAG Pipeline - API key is optional
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
rag = RAGPipeline(GEMINI_API_KEY)

class SearchRequest(BaseModel):
    query: str
    topic: Optional[str] = None
    difficulty: Optional[str] = None
    top_k: int = 5

class QuestionResponse(BaseModel):
    id: str
    question: str
    topic: str
    difficulty: str
    answer: str
    explanation: str

@app.post("/search", response_model=List[QuestionResponse])
async def search_questions(request: SearchRequest):
    """
    Search for interview questions based on natural language query with optional filters.
    """
    try:
        # Generate embedding for query
        query_embedding = embedder.generate_embeddings([request.query])[0]

        # Search vector store
        retrieved = vector_store.search_questions(
            query_embedding,
            top_k=request.top_k,
            topic=request.topic,
            difficulty=request.difficulty
        )

        # Generate explanations using RAG
        results = rag.generate_explanations(retrieved)

        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/topics")
async def get_topics():
    """
    Get list of available topics.
    """
    topics = list(set(q["topic"] for q in questions))
    return {"topics": topics}

@app.get("/difficulties")
async def get_difficulties():
    """
    Get list of available difficulty levels.
    """
    difficulties = list(set(q["difficulty"] for q in questions))
    return {"difficulties": difficulties}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)