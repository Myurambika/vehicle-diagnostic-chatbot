import streamlit as st
from rag_pipeline import load_and_process_pdf, create_vector_store, retrieve
import google.generativeai as genai
import os

st.set_page_config(page_title="Vehicle Diagnostic Chatbot", page_icon="🚗", layout="wide")

st.title("🚗 Vehicle Diagnostic Chatbot")

# Initialize session state for API key
if "api_key" not in st.session_state:
    # Try to load from Streamlit secrets
    try:
        st.session_state.api_key = st.secrets["GOOGLE_API_KEY"]
    except:
        st.session_state.api_key = ""

if "show_api_input" not in st.session_state:
    st.session_state.show_api_input = False

# Sidebar for API key configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    if st.session_state.api_key:
        st.success("✅ API Key Loaded (from secrets.toml)")
        if st.button("🔄 Change API Key"):
            st.session_state.show_api_input = True
    else:
        st.warning("⚠️ No API key found")
        st.session_state.show_api_input = True
    
    if st.session_state.get("show_api_input", False):
        api_key_input = st.text_input(
            "Enter your API Key",
            type="password",
            placeholder="Paste your API key here"
        )
        
        if api_key_input:
            st.session_state.api_key = api_key_input
            st.success("✅ API Key updated!")
            st.session_state.show_api_input = False
            st.rerun()
        
        st.markdown("""
        **Get your API key:**
        1. Go to https://makersuite.google.com/app
        2. Create a new API key
        3. To make it permanent, edit `.streamlit/secrets.toml` and add your key
        """)

@st.cache_resource
def setup():
    texts = load_and_process_pdf("data/manual.pdf")
    vector_store = create_vector_store(texts)
    return vector_store

def generate_response(query, context, api_key):
    try:
        genai.configure(api_key=api_key)
        
        # Get available models
        models = genai.list_models()
        available_models = [m.name.split('/')[-1] for m in models if 'generateContent' in m.supported_generation_methods]
        
        # Try to use the latest available model
        model_name = "gemini-1.5-pro" if "gemini-1.5-pro" in available_models else available_models[0] if available_models else "gemini-1.5-pro"
        
        model = genai.GenerativeModel(model_name)
        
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
    except Exception as e:
        return f"❌ Error: {str(e)}"

# Load vector store
vector_store = setup()

# Main chat interface
col1, col2 = st.columns([4, 1])

with col1:
    query = st.text_input("Enter vehicle issue:", placeholder="e.g., Car not starting, Engine overheating...")

with col2:
    submit_button = st.button("🔍 Diagnose", use_container_width=True)

# Process query
if submit_button or query:
    if not st.session_state.api_key:
        st.error("❌ Please configure your API key in the sidebar first!")
    elif not query:
        st.warning("⚠️ Please enter a vehicle issue to diagnose")
    else:
        with st.spinner("🔄 Analyzing..."):
            docs = retrieve(query, vector_store)
            context = " ".join([doc.page_content for doc in docs])
            answer = generate_response(query, context, st.session_state.api_key)
            
            st.markdown("### 📋 Diagnosis Result:")
            st.success(answer)
            
            with st.expander("📚 Source Information"):
                st.markdown("**Retrieved context from manual:**")
                st.write(context)
