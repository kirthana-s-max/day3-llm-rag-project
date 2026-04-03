# Day 3 — LLM + RAG + Agents Project

A mini production-style AI project built with FastAPI, Groq LLM, LangChain, and FAISS.

## Project Structure
```
day3_llm_project/
├── app.py              # FastAPI server
├── model/llm.py        # Groq LLM function
├── rag/pipeline.py     # RAG pipeline
├── utils/agent.py      # Agent logic
├── data/sample.txt     # Document for RAG
├── requirements.txt    # Dependencies
└── .env                # API keys (not pushed to GitHub)
```

## API Endpoints
| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Health check |
| `/ask` | POST | Ask LLM a question |
| `/rag` | POST | Ask question based on document |
| `/predict` | POST | Agent decides LLM or RAG |

## How to Run

### 1. Clone the repo
git clone <your-repo-url>
cd day3_llm_project

### 2. Create virtual environment
python -m venv venv
venv\Scripts\activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Add your API key
Create a .env file:
GROQ_API_KEY=your-groq-api-key

### 5. Run the server
uvicorn app:app --reload

### 6. Test it
Visit http://127.0.0.1:8000/docs

## Tools Used
- FastAPI
- Groq LLM (llama-3.3-70b-versatile)
- LangChain
- FAISS
- Sentence Transformers
- Python 3.12 
``` 