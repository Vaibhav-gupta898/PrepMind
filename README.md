# AI Interview Preparation Assistant

An AI-powered system that helps students prepare for technical interviews by retrieving relevant interview questions using semantic search and explaining answers using a Retrieval-Augmented Generation (RAG) pipeline.

## Problem Statement

Students preparing for technical interviews struggle to find relevant interview questions and clear explanations. Traditional keyword search systems do not understand the semantic meaning of queries.

This project solves that problem using embeddings, vector search, and a RAG pipeline.

## Features

- **Semantic Search**: Use natural language queries to find relevant interview questions
- **Vector Database**: Store question embeddings in Endee Vector Database for efficient similarity search
- **RAG Pipeline**: Generate detailed explanations using Google Gemini API
- **Filtering**: Filter questions by topic and difficulty level
- **Web Interface**: Simple Streamlit frontend for easy interaction

## Tech Stack

- **Programming Language**: Python
- **Backend Framework**: FastAPI
- **Machine Learning**: Sentence Transformers (all-MiniLM-L6-v2)
- **Large Language Model**: Google Gemini API
- **Vector Database**: Endee
- **Frontend**: Streamlit

## System Architecture

```
Dataset → Embedding Generation → Store in Endee Vector Database

User Query → Query Embedding → Semantic Search in Endee → Retrieve Top Questions → RAG Pipeline → AI Explanation
```

## How Endee Vector Database is Used

Endee is used as the core vector storage system:

1. **Index Creation**: A cosine similarity index is created with INT8 quantization for efficiency
2. **Data Storage**: Question embeddings are stored with metadata (question text, topic, difficulty, answer)
3. **Filtering**: Metadata filters allow searching within specific topics or difficulty levels
4. **Similarity Search**: Cosine similarity search retrieves the most relevant questions

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd ai-interview-prep-assistant
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Endee Vector Database**:
   ```bash
   # Using Docker (recommended)
   mkdir endee && cd endee
   # Create docker-compose.yml with the content from Endee docs
   docker compose up -d
   # Or follow https://github.com/endee-io/endee for installation
   ```

4. **Set environment variables**:
   ```bash
   export GEMINI_API_KEY="your-gemini-api-key"
   export BACKEND_URL="http://localhost:8000"  # For frontend
   ```

## Setup Instructions

1. **Start the backend**:
   ```bash
   cd backend
   python main.py
   ```

2. **Start the frontend** (in a new terminal):
   ```bash
   cd frontend
   streamlit run app.py
   ```

3. **Access the application**:
   - Backend API: http://localhost:8000
   - Frontend: http://localhost:8501

## Example Queries

- "Data structures interview questions about trees"
- "Operating system concepts for beginners"
- "Database normalization problems"

## Example Output

**Query:** Data structures interview questions about trees

**Results:**
1. **Question:** What is a Binary Search Tree?
   - **Topic:** Data Structures
   - **Difficulty:** Easy
   - **Answer:** A Binary Search Tree is a tree data structure where the left subtree contains smaller values and the right subtree contains larger values.
   - **AI Explanation:** A Binary Search Tree is a hierarchical data structure where each node has at most two children. The left subtree contains values smaller than the node and the right subtree contains larger values. This structure enables efficient search, insertion, and deletion operations with average time complexity of O(log n).

## Dataset

The system uses a dataset of 500+ interview questions covering:

- Data Structures
- Algorithms
- Operating Systems
- DBMS
- Computer Networks

Each question includes:
- id
- topic
- difficulty (Easy/Medium/Hard)
- question
- answer

## API Endpoints

- `POST /search`: Search questions with query and filters
- `GET /topics`: Get available topics
- `GET /difficulties`: Get available difficulty levels

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

MIT License