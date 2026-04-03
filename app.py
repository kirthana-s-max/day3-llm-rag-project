from fastapi import FastAPI
from pydantic import BaseModel
from model.llm import ask_llm
from rag.pipeline import ask_rag 
from utils.agent import agent_decide

app = FastAPI()

class Query(BaseModel):
    prompt: str

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/ask")
def ask(query: Query):
    response = ask_llm(query.prompt)
    return {"response": response}

@app.post("/rag")
def rag(query: Query):
    response = ask_rag(query.prompt)
    return {"response": response} 
@app.post("/predict")
def predict(query: Query):
    result = agent_decide(query.prompt)
    return result 