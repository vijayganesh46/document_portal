import streamlit as st
import requests

API_BASE = "http://127.0.0.1:8000"

st.set_page_config(page_title="Document Portal", layout="wide", page_icon="📚")

st.title("📚 Document Portal")

tab1, tab2, tab3 = st.tabs(["Document Analysis", "Document Compare", "Doc Chat"])

with tab1:
    st.header("🔎 Analyze a Document")
    st.markdown("Upload a PDF and get structured analysis.")
    uploaded_file = st.file_uploader("Upload PDF", type="pdf", key="an_file")
    
    if st.button("Run Analysis", key="btn_analyze"):
        if uploaded_file is not None:
            with st.spinner("Running analysis..."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                    res = requests.post(f"{API_BASE}/analyze", files=files)
                    if res.status_code == 200:
                        st.json(res.json())
                    else:
                        st.error(f"Error {res.status_code}: {res.text}")
                except Exception as e:
                    st.error(f"Failed to connect to backend: {e}")
        else:
            st.warning("Please upload a PDF file.")

with tab2:
    st.header("🆚 Compare Two Documents")
    st.markdown("Upload a reference PDF and an actual PDF to see page-wise differences.")
    col1, col2 = st.columns(2)
    with col1:
        ref_file = st.file_uploader("Reference PDF", type="pdf", key="cmp_ref")
    with col2:
        act_file = st.file_uploader("Actual PDF", type="pdf", key="cmp_act")
        
    if st.button("Compare"):
        if ref_file and act_file:
            with st.spinner("Comparing..."):
                try:
                    files = {
                        "reference": (ref_file.name, ref_file.getvalue(), "application/pdf"),
                        "actual": (act_file.name, act_file.getvalue(), "application/pdf")
                    }
                    res = requests.post(f"{API_BASE}/compare", files=files)
                    if res.status_code == 200:
                        data = res.json()
                        st.success(f"Comparison Complete. Session ID: {data.get('session_id', 'N/A')}")
                        if "rows" in data and data["rows"]:
                            st.table(data["rows"])
                        else:
                            st.info("No differences found.")
                    else:
                        st.error(f"Error {res.status_code}: {res.text}")
                except Exception as e:
                    st.error(f"Failed to connect to backend: {e}")
        else:
            st.warning("Please upload both PDFs.")

with tab3:
    st.header("💬 Chat with your Documents")
    st.markdown("Upload PDF/DOCX/TXT; we’ll index to FAISS and enable RAG chat.")
    
    st.subheader("1. Build Index")
    chat_files = st.file_uploader("Upload files", type=["pdf", "docx", "txt"], accept_multiple_files=True, key="chat_files")
    
    col3, col4, col5 = st.columns(3)
    with col3:
        session_id = st.text_input("Session ID (optional)", help="Leave blank for auto session")
    with col4:
        chunk_size = st.number_input("Chunk size", value=1000, min_value=200, step=100)
    with col5:
        chunk_overlap = st.number_input("Chunk overlap", value=200, min_value=0, step=50)
        
    col6, col7 = st.columns(2)
    with col6:
        top_k = st.number_input("Top-K", value=5, min_value=1, max_value=20)
    with col7:
        use_session = st.checkbox("Use session-based FAISS", value=True)
        
    if 'current_session' not in st.session_state:
        st.session_state.current_session = None

    if st.button("Build / Update Index"):
        if chat_files:
            with st.spinner("Building index..."):
                try:
                    files = [("files", (f.name, f.getvalue(), "application/octet-stream")) for f in chat_files]
                    data = {
                        "use_session_dirs": str(use_session).lower(),
                        "chunk_size": chunk_size,
                        "chunk_overlap": chunk_overlap,
                        "k": top_k
                    }
                    if session_id:
                        data["session_id"] = session_id
                        
                    res = requests.post(f"{API_BASE}/chat/index", files=files, data=data)
                    if res.status_code == 200:
                        res_data = res.json()
                        st.session_state.current_session = res_data.get("session_id")
                        st.success(f"Index built! Session: {st.session_state.current_session}")
                    else:
                        st.error(f"Error {res.status_code}: {res.text}")
                except Exception as e:
                    st.error(f"Failed to connect to backend: {e}")
        else:
            st.warning("Upload at least one file.")
            
    st.divider()
    
    st.subheader("2. Ask Questions")
    question = st.text_input("Your Question", placeholder="Ask a question about your documents...")
    if st.button("Send"):
        if question:
            if use_session and not st.session_state.current_session:
                st.warning("Build the index first (session-based mode is ON).")
            else:
                with st.spinner("Thinking..."):
                    try:
                        data = {
                            "question": question,
                            "use_session_dirs": str(use_session).lower(),
                            "k": top_k
                        }
                        if use_session and st.session_state.current_session:
                            data["session_id"] = st.session_state.current_session
                            
                        res = requests.post(f"{API_BASE}/chat/query", data=data)
                        if res.status_code == 200:
                            ans_data = res.json()
                            st.write("**Answer:**")
                            st.info(ans_data.get("answer", "No answer."))
                            st.caption(f"Engine: {ans_data.get('engine', 'N/A')} | Search K: {ans_data.get('k', 'N/A')}")
                        else:
                            st.error(f"Error {res.status_code}: {res.text}")
                    except Exception as e:
                        st.error(f"Failed to connect to backend: {e}")
        else:
            st.warning("Please enter a question.")
