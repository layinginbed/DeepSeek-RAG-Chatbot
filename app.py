import streamlit as st
import requests
import json
from utils.retriever_pipeline import retrieve_documents
from utils.doc_handler import process_documents
from sentence_transformers import CrossEncoder
import torch
import os
from dotenv import load_dotenv, find_dotenv
torch.classes.__path__ = [os.path.join(torch.__path__[0], torch.classes.__file__)]  # Fix for torch classes not found error
load_dotenv(find_dotenv())  # Loads .env file contents into the application based on key-value pairs defined therein, making them accessible via 'os' module functions like os.getenv().

OLLAMA_BASE_URL = os.getenv("OLLAMA_API_URL", "http://localhost:11434")
OLLAMA_API_URL = f"{OLLAMA_BASE_URL}/api/generate"
MODEL= os.getenv("MODEL", "deepseek-r1:7b")                                                      #Make sure you have it installed in ollama
EMBEDDINGS_MODEL = "nomic-embed-text:latest"
CROSS_ENCODER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"

device = "cuda" if torch.cuda.is_available() else "cpu"

reranker = None                                                        # 🚀 Initialize Cross-Encoder (Reranker) at the global level

def load_crossencoder_model():
    """加载 CrossEncoder 模型，优先使用本地缓存"""
    global reranker

    if reranker is not None:
        return reranker

    try:
        # 检查本地缓存
        import os
        from pathlib import Path

        cache_dir = Path.home() / ".cache" / "huggingface" / "transformers" / f"models--{CROSS_ENCODER_MODEL.replace('/', '--')}"

        if cache_dir.exists():
            st.info(f"📁 使用本地缓存模型")
            model_path = str(cache_dir)
        else:
            st.info(f"🌐 使用在线模型: {CROSS_ENCODER_MODEL}")
            model_path = CROSS_ENCODER_MODEL

        # 显示加载状态
        with st.spinner(f"正在加载 CrossEncoder 模型..."):
            reranker = CrossEncoder(model_path, device=device)

        st.success("✅ CrossEncoder 模型加载成功!")
        st.info(f"📱 运行设备: {device}")
        return reranker

    except Exception as e:
        error_msg = f"❌ CrossEncoder 模型加载失败: {str(e)}"
        st.error(error_msg)

        # 提供解决方案提示
        st.warning("""
        💡 **解决方案:**
        1. 运行预下载脚本: `python download_models.py`
        2. 检查网络连接
        3. 确保有足够的磁盘空间
        """)

        return None

# 延迟加载模型（只在需要时加载）
# reranker 将在第一次使用时通过 load_crossencoder_model() 加载


st.set_page_config(page_title="DeepGraph RAG-Pro", layout="wide")      # ✅ Streamlit configuration

# Custom CSS - 黑色主题，高对比度设计
st.markdown("""
    <style>
        /* 主背景设为黑色 */
        .stApp {
            background-color: #000000;
            color: #ffffff;
        }

        /* 标题颜色 */
        h1 {
            color: #00FF99;
            text-align: center;
        }

        /* 侧边栏背景 */
        .css-1d391kg {
            background-color: #1a1a1a;
        }

        /* 对话框基础样式 */
        .stChatMessage {
            border-radius: 15px;
            padding: 15px;
            margin: 10px 0;
            border: 1px solid #333;
        }

        /* 用户对话框 - 蓝色主题 */
        .stChatMessage.user {
            background-color: #1e3a8a;
            color: #ffffff;
            border-left: 4px solid #3b82f6;
        }

        /* 机器人对话框 - 绿色主题 */
        .stChatMessage.assistant {
            background-color: #064e3b;
            color: #ffffff;
            border-left: 4px solid #10b981;
        }

        /* 按钮样式 */
        .stButton>button {
            background-color: #00AAFF;
            color: white;
            border: none;
            border-radius: 8px;
        }

        /* 输入框样式 */
        .stTextInput>div>div>input {
            background-color: #2d2d2d;
            color: #ffffff;
            border: 1px solid #555;
        }

        /* 文件上传区域 */
        .stFileUploader>div {
            background-color: #2d2d2d;
            border: 1px solid #555;
        }

        /* 滑块样式 */
        .stSlider>div>div>div>div {
            background-color: #00AAFF;
        }

        /* 复选框样式 */
        .stCheckbox>label {
            color: #ffffff;
        }
    </style>
""", unsafe_allow_html=True)


                                                                                    # Manage Session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "retrieval_pipeline" not in st.session_state:
    st.session_state.retrieval_pipeline = None
if "rag_enabled" not in st.session_state:
    st.session_state.rag_enabled = False
if "documents_loaded" not in st.session_state:
    st.session_state.documents_loaded = False


with st.sidebar:                                                                        # 📁 Sidebar
    st.header("📁 Document Management")
    uploaded_files = st.file_uploader(
        "Upload documents (PDF/DOCX/TXT)",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )
    
    if uploaded_files and not st.session_state.documents_loaded:
        with st.spinner("Processing documents..."):
            # 在处理文档时加载 reranker
            current_reranker = load_crossencoder_model()
            process_documents(uploaded_files, current_reranker, EMBEDDINGS_MODEL, OLLAMA_BASE_URL)
            st.success("Documents processed!")
    
    st.markdown("---")
    st.header("⚙️ RAG Settings")
    
    st.session_state.rag_enabled = st.checkbox("Enable RAG", value=True)
    st.session_state.enable_hyde = st.checkbox("Enable HyDE", value=True)
    st.session_state.enable_reranking = st.checkbox("Enable Neural Reranking", value=True)
    st.session_state.enable_graph_rag = st.checkbox("Enable GraphRAG", value=True)
    st.session_state.temperature = st.slider("Temperature", 0.0, 1.0, 0.3, 0.05)
    st.session_state.max_contexts = st.slider("Max Contexts", 1, 5, 3)
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

    # 🚀 Footer (Bottom Right in Sidebar) For some Credits :)
    st.sidebar.markdown("""
        <div style="position: absolute; top: 20px; right: 10px; font-size: 12px; color: gray;">
            <b>Developed by:</b> N Sai Akhil &copy; All Rights Reserved 2025
        </div>
    """, unsafe_allow_html=True)

# 💬 Chat Interface
st.title("🤖 DeepGraph RAG-Pro")
st.caption("Advanced RAG System with GraphRAG, Hybrid Retrieval, Neural Reranking and Chat History")

# Display messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about your documents..."):
    chat_history = "\n".join([msg["content"] for msg in st.session_state.messages[-5:]])  # Last 5 messages
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        # 🚀 Build context
        context = ""
        if st.session_state.rag_enabled and st.session_state.retrieval_pipeline:
            try:
                docs = retrieve_documents(prompt, OLLAMA_API_URL, MODEL, chat_history)
                context = "\n".join(
                    f"[Source {i+1}]: {doc.page_content}" 
                    for i, doc in enumerate(docs)
                )
            except Exception as e:
                st.error(f"Retrieval error: {str(e)}")
        
        # 🚀 Structured Prompt
        system_prompt = f"""Use the chat history to maintain context:
            Chat History:
            {chat_history}

            Analyze the question and context through these steps:
            1. Identify key entities and relationships
            2. Check for contradictions between sources
            3. Synthesize information from multiple contexts
            4. Formulate a structured response

            Context:
            {context}

            Question: {prompt}
            Answer:"""
        
        # Stream response
        response = requests.post(
            OLLAMA_API_URL,
            json={
                "model": MODEL,
                "prompt": system_prompt,
                "stream": True,
                "options": {
                    "temperature": st.session_state.temperature,  # Use dynamic user-selected value
                    "num_ctx": 4096
                }
            },
            stream=True
        )
        try:
            for line in response.iter_lines():
                if line:
                    data = json.loads(line.decode())
                    token = data.get("response", "")
                    full_response += token
                    response_placeholder.markdown(full_response + "▌")
                    
                    # Stop if we detect the end token
                    if data.get("done", False):
                        break
                        
            response_placeholder.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            st.error(f"Generation error: {str(e)}")
            st.session_state.messages.append({"role": "assistant", "content": "Sorry, I encountered an error."})
