# Techify RAG Agent

This project creates a Retrieval-Augmented Generation (RAG) chatbot using:

- ChromaDB for vector storage
- SentenceTransformers for embeddings
- Groq LLaMA-3 for inference
- Flask for a simple web interface

## Features

- Scrapes the Techify website
- Splits, embeds, and stores the text
- Answers questions using relevant context
- Flask-based UI with Docker support

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/techify-rag-agent.git
cd techify-rag-agent
```

### 2. Set Environment Variable
Create a `.env` file:
```
GROQ_API_KEY=your_groq_api_key_here
```

### 3. Build and Run with Docker
```bash
docker build -t techify-agent .
docker run -p 5000:5000 techify-agent
```

### 4. Access the App
Open [http://localhost:5000](http://localhost:5000) in your browser.

## License
MIT