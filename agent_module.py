import os
import requests
from bs4 import BeautifulSoup
from sentence_transformers import SentenceTransformer
import chromadb
from dotenv import load_dotenv

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
chroma_client = chromadb.PersistentClient(path="techify_chroma")
collection = chroma_client.get_or_create_collection(name="techify_collection")

def scrape_techify(base_url):
    response = requests.get(base_url)
    soup = BeautifulSoup(response.text, features="lxml")
    paragraphs = soup.find_all("p")
    content = "\n".join(p.get_text() for p in paragraphs)
    return content

def split_text(text, chunk_size=500, chunk_overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - chunk_overlap
    return chunks

def embed_and_store(text_chunks):
    for i, chunk in enumerate(text_chunks):
        embedding = embedding_model.encode(chunk).tolist()
        collection.add(
            documents=[chunk],
            embeddings=[embedding],
            ids=[f"techify_chunk_{i}"]
        )

def retrieve_context(query, k=4):
    query_embedding = embedding_model.encode(query).tolist()
    results = collection.query(query_embeddings=[query_embedding], n_results=k)
    return "\n".join(results["documents"][0])

def query_groq_llama3(question, context):
    headers = {
        "Authorization": f"Bearer {groq_api_key}",
        "Content-Type": "application/json"
    }
    body = {
        "model": "llama3-70b-8192",
        "temperature": 0.3,
        "messages": [
            {"role": "system", "content": "You are a helpful agent answering questions based on Techify website."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
        ]
    }
    response = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=body)
    return response.json()["choices"][0]["message"]["content"]

class TechifyAgent:
    def __init__(self):
        pass

    def load_data(self, url: str):
        content = scrape_techify(url)
        chunks = split_text(content)
        embed_and_store(chunks)
        return f"Loaded and embedded data from {url}"

    def ask(self, question: str):
        context = retrieve_context(question)
        answer = query_groq_llama3(question, context)
        return answer