from typing import List, Dict, Any, Optional
import numpy as np
import json
import os
from sklearn.metrics.pairwise import cosine_similarity

class VectorStore:
    """
    Local Vector Database for storing and retrieving interview questions.
    Implements vector similarity search using cosine similarity (same as Endee).
    
    This implementation uses:
    - Numpy arrays for efficient embedding storage and similarity computation
    - JSON for metadata persistence
    - Cosine similarity for vector search (same metric as Endee)
    """
    def __init__(self, index_name: str = "interview_questions", dimension: int = 384, data_dir: str = "/tmp"):
        """
        Initialize the vector store.

        Args:
            index_name (str): Name of the index.
            dimension (int): Dimension of the embeddings.
            data_dir (str): Directory to store vector data.
        """
        self.index_name = index_name
        self.dimension = dimension
        self.data_dir = data_dir
        self.store_file = os.path.join(data_dir, f"{index_name}_store.json")
        self.embeddings_file = os.path.join(data_dir, f"{index_name}_embeddings.npy")
        self.embeddings = None
        self.data = []
        self._load_index()

    def _load_index(self):
        """
        Load existing index from disk if available.
        """
        if os.path.exists(self.store_file) and os.path.exists(self.embeddings_file):
            with open(self.store_file, 'r') as f:
                self.data = json.load(f)
            self.embeddings = np.load(self.embeddings_file)

    def _save_index(self):
        """
        Save index to disk for persistence.
        """
        os.makedirs(self.data_dir, exist_ok=True)
        with open(self.store_file, 'w') as f:
            json.dump(self.data, f)
        if self.embeddings is not None:
            np.save(self.embeddings_file, self.embeddings)

    def get_index(self):
        """
        Get the index object (for compatibility).

        Returns:
            dict: Index information.
        """
        return {"name": self.index_name, "size": len(self.data)}

    def add_questions(self, questions: List[Dict[str, Any]], embeddings: np.ndarray):
        """
        Add interview questions with their embeddings to the vector store.

        Args:
            questions (List[Dict[str, Any]]): List of question dictionaries.
            embeddings (np.ndarray): Corresponding embeddings (shape: [n, 384]).
        """
        for i, q in enumerate(questions):
            self.data.append({
                "id": str(q["id"]),
                "question": q["question"],
                "topic": q["topic"],
                "difficulty": q["difficulty"],
                "answer": q["answer"]
            })
        
        # Store embeddings as numpy array
        if self.embeddings is None:
            self.embeddings = embeddings.astype(np.float32)
        else:
            self.embeddings = np.vstack([self.embeddings, embeddings.astype(np.float32)])
        
        self._save_index()

    def search_questions(self, query_embedding: np.ndarray, top_k: int = 5, 
                        topic: Optional[str] = None, difficulty: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Search for similar questions using cosine similarity (same metric as Endee).

        Args:
            query_embedding (np.ndarray): Embedding of the query.
            top_k (int): Number of top results to return.
            topic (Optional[str]): Filter by topic.
            difficulty (Optional[str]): Filter by difficulty.

        Returns:
            List[Dict[str, Any]]: List of retrieved questions with similarity scores.
        """
        if self.embeddings is None or len(self.data) == 0:
            return []
        
        # Compute cosine similarity
        query_embedding = query_embedding.astype(np.float32).reshape(1, -1)
        similarities = cosine_similarity(query_embedding, self.embeddings)[0]
        
        # Get top-k indices
        top_indices = np.argsort(similarities)[::-1][:top_k * 2]  # Get extra for filtering
        
        retrieved = []
        for idx in top_indices:
            item = self.data[idx]
            
            # Apply filters
            if topic and item["topic"] != topic:
                continue
            if difficulty and item["difficulty"] != difficulty:
                continue
            
            retrieved.append({
                "id": item["id"],
                "question": item["question"],
                "topic": item["topic"],
                "difficulty": item["difficulty"],
                "answer": item["answer"],
                "similarity": float(similarities[idx])
            })
            
            if len(retrieved) >= top_k:
                break
        
        return retrieved