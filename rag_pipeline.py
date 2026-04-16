from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def create_sample_pdf(pdf_path):
    """Create a sample vehicle diagnostic manual PDF"""
    os.makedirs(os.path.dirname(pdf_path), exist_ok=True)
    
    c = canvas.Canvas(pdf_path, pagesize=letter)
    width, height = letter
    
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Vehicle Diagnostic Manual")
    
    c.setFont("Helvetica", 10)
    y = height - 100
    line_height = 15
    
    content = [
        "ENGINE PROBLEMS",
        "1. Car Not Starting",
        "   Causes: Dead battery, faulty starter, fuel pump issues",
        "   Solution: Check battery voltage, test starter motor, inspect fuel pump",
        "",
        "2. Engine Overheating",
        "   Causes: Low coolant, failed thermostat, broken fan belt",
        "   Solution: Top up coolant, replace thermostat, check fan belt condition",
        "",
        "BRAKE ISSUES",
        "1. Soft Brake Pedal",
        "   Causes: Air in brake lines, worn brake pads, leak in brake fluid",
        "   Solution: Bleed brake lines, replace pads, check for leaks",
        "",
        "2. Brake Noise",
        "   Causes: Worn brake pads, dirty rotors, damaged caliper",
        "   Solution: Replace brake pads, clean rotors, service caliper",
        "",
        "BATTERY PROBLEMS",
        "1. Battery Drains Quickly",
        "   Causes: Faulty alternator, parasitic drain, old battery",
        "   Solution: Test alternator output, check for parasitic loads, replace battery",
        "",
        "2. Battery Warning Light On",
        "   Causes: Low battery charge, weak alternator, loose connection",
        "   Solution: Charge battery, test alternator, check cable connections",
        "",
        "TRANSMISSION ISSUES",
        "1. Transmission Slipping",
        "   Causes: Low fluid, worn clutch, filter clogged",
        "   Solution: Top up fluid, replace clutch, clean/replace filter",
        "",
        "2. Hard Shifts",
        "   Causes: Cold engine, worn engine mounts, transmission control issues",
        "   Solution: Warm up engine, check engine mounts, scan for codes",
    ]
    
    for line in content:
        if y < 50:
            c.showPage()
            c.setFont("Helvetica", 10)
            y = height - 50
        c.drawString(50, y, line)
        y -= line_height
    
    c.save()

def load_and_process_pdf(pdf_path):
    if not os.path.exists(pdf_path):
        create_sample_pdf(pdf_path)
    
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    texts = splitter.split_documents(documents)

    return texts

def create_vector_store(texts):
    embeddings = HuggingFaceEmbeddings(model_name='all-MiniLM-L6-v2')
    vector_store = FAISS.from_documents(texts, embeddings)
    return vector_store

def retrieve(query, vector_store):
    docs = vector_store.similarity_search(query, k=3)
    return docs
