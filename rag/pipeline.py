import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from model.llm import ask_llm

# 1. Load document
loader = TextLoader("data/sample.txt")
docs = loader.load() 

# 2. Chunk text
splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=20)
chunks = splitter.split_documents(docs)

# 3. Embed and store
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = FAISS.from_documents(chunks, embeddings)

# 4. Retrieve and answer
def ask_rag(query: str) -> str:
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    relevant_chunks = retriever.invoke(query)
    context = "\n".join([doc.page_content for doc in relevant_chunks])
    prompt = f"Based on this context:\n{context}\n\nAnswer this question: {query}"
    return ask_llm(prompt) 