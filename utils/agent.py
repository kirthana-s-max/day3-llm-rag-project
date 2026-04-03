from model.llm import ask_llm
from rag.pipeline import ask_rag

RAG_KEYWORDS = ["document", "according to", "based on", "text", "file", "what does it say"]

def agent_decide(query: str) -> dict:
    query_lower = query.lower()
    use_rag = any(keyword in query_lower for keyword in RAG_KEYWORDS)
    
    if use_rag:
        response = ask_rag(query)
        source = "RAG"
    else:
        response = ask_llm(query)
        source = "LLM"
    
    return {"source": source, "response": response} 