# 🚗 Vehicle Diagnostic Chatbot (Fast Rebuild Guide)

## 🎯 Goal
Build an AI-powered chatbot that:
- Takes vehicle symptoms
- Uses RAG (PDF + AI)
- Gives Issue, Cause, Solution

---

## ⏱️ Timeline
Complete within 3–5 hours

---

## 🧩 Step 1: Setup Project

Create folder:
vehicle-diagnostic

Inside:
- app.py
- rag_pipeline.py
- requirements.txt
- data/manual.pdf

Install dependencies:
pip install streamlit langchain faiss-cpu sentence-transformers pypdf google-generativeai

---

## 📄 Step 2: Add Data
Put any vehicle manual PDF inside:
data/manual.pdf

---

## 🧠 Step 3: RAG Pipeline (rag_pipeline.py)

```python
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from sentence_transformers import SentenceTransformer

def load_and_process_pdf(pdf_path):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    texts = splitter.split_documents(documents)

    return texts

def create_vector_store(texts):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = [model.encode(text.page_content) for text in texts]
    vector_store = FAISS.from_embeddings(embeddings, texts)
    return vector_store

def retrieve(query, vector_store):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    query_embedding = model.encode(query)
    docs = vector_store.similarity_search_by_vector(query_embedding, k=3)
    return docs
```

---

## 🤖 Step 4: Gemini Setup

Get API key:
https://makersuite.google.com/app

---

## 🌐 Step 5: Main App (app.py)

```python
import streamlit as st
from rag_pipeline import load_and_process_pdf, create_vector_store, retrieve
import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-pro")

def generate_response(query, context):
    prompt = f"""
    You are a vehicle diagnostic assistant.

    Context:
    {context}

    Question:
    {query}

    Provide:
    Issue:
    Cause:
    Solution:
    """
    response = model.generate_content(prompt)
    return response.text

st.title("🚗 Vehicle Diagnostic Chatbot")

@st.cache_resource
def setup():
    texts = load_and_process_pdf("data/manual.pdf")
    vector_store = create_vector_store(texts)
    return vector_store

vector_store = setup()

query = st.text_input("Enter vehicle issue:")

if query:
    docs = retrieve(query, vector_store)
    context = " ".join([doc.page_content for doc in docs])
    answer = generate_response(query, context)
    st.write(answer)
```

---

## ▶️ Step 6: Run Project

```bash
streamlit run app.py
```

---

## ✅ Output Example

Input:
Car not starting

Output:
Issue: Battery failure  
Cause: Low charge  
Solution: Replace or recharge battery  

---

## 🚀 Next Improvements
- Add dropdown (Engine, Brake, Battery)
- Add voice input
- Add login system
- Deploy online

---

## 🎯 Interview Line

“I built an AI-powered vehicle diagnostic chatbot using RAG architecture that retrieves data from vehicle manuals and provides intelligent issue diagnosis.”

---

🔥 DONE – Your project is ready!
