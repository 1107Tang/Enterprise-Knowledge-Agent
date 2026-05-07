import streamlit as st
import os
import tempfile
from app import DocumentLoader, VectorStoreManager, RAGChain

# 页面配置
st.set_page_config(
    page_title="企业知识库智能问答系统",
    page_icon="🤖",
    layout="wide"
)

# 初始化 Session State
if "vector_store_manager" not in st.session_state:
    st.session_state.vector_store_manager = VectorStoreManager()
    
if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = RAGChain(st.session_state.vector_store_manager)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []


def save_uploaded_file(uploaded_file):
    """保存上传的文件"""
    temp_dir = "temp_uploads"
    os.makedirs(temp_dir, exist_ok=True)
    
    file_path = os.path.join(temp_dir, uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return file_path


def process_document(file_path):
    """处理文档并添加到向量库"""
    try:
        # 加载文档
        print(f"正在加载文档: {file_path}")
        documents = DocumentLoader.load_document(file_path)
        print(f"文档加载成功,共 {len(documents)} 页")
        
        # 文档分块
        print("正在分块...")
        chunks = st.session_state.vector_store_manager.split_documents(documents)
        print(f"分块完成,共 {len(chunks)} 块")
        
        # 添加到向量库
        print("正在向量化并保存...")
        st.session_state.vector_store_manager.add_documents(chunks)
        print("文档处理完成")
        
        return True
    except Exception as e:
        print(f"文档处理失败: {str(e)}")
        import traceback
        traceback.print_exc()
        st.error(f"文档处理失败: {str(e)}")
        return False


# 侧边栏 - 文档上传
with st.sidebar:
    st.title("📚 知识库管理")
    st.markdown("---")
    
    # 文件上传
    uploaded_files = st.file_uploader(
        "上传文档 (PDF/Word/TXT)",
        type=["pdf", "docx", "doc", "txt"],
        accept_multiple_files=True
    )
    
    if uploaded_files:
        st.markdown(f"**已选择 {len(uploaded_files)} 个文件**")
        
        if st.button("🚀 开始处理文档", type="primary"):
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            success_count = 0
            for i, uploaded_file in enumerate(uploaded_files):
                status_text.text(f"正在处理: {uploaded_file.name}")
                
                # 保存文件
                file_path = save_uploaded_file(uploaded_file)
                
                # 处理文档
                if process_document(file_path):
                    success_count += 1
                    if uploaded_file.name not in st.session_state.uploaded_files:
                        st.session_state.uploaded_files.append(uploaded_file.name)
                
                # 更新进度条
                progress_bar.progress((i + 1) / len(uploaded_files))
            
            status_text.text(f"✅ 完成! 成功处理 {success_count}/{len(uploaded_files)} 个文件")
            st.success(f"成功处理 {success_count} 个文档!")
    
    st.markdown("---")
    
    # 显示已上传的文档列表
    if st.session_state.uploaded_files:
        st.subheader("📄 已上传文档")
        for file_name in st.session_state.uploaded_files:
            st.text(f"✓ {file_name}")
    
    st.markdown("---")
    
    # 清空知识库
    if st.button("🗑️ 清空知识库", type="secondary"):
        if os.path.exists("vectorstore"):
            import shutil
            shutil.rmtree("vectorstore")
            st.session_state.vector_store_manager = VectorStoreManager()
            st.session_state.rag_chain = RAGChain(st.session_state.vector_store_manager)
            st.session_state.uploaded_files = []
            st.success("知识库已清空!")
            st.rerun()


# 主界面
st.title("🤖 企业知识库智能问答系统")
st.markdown("上传 PDF/Word/TXT 文档,智能检索并精准回答问题,支持溯源展示")

# 清空对话按钮
col1, col2, col3 = st.columns([3, 1, 3])
with col2:
    if st.button("🗑️ 清空对话", use_container_width=True):
        st.session_state.rag_chain.clear_history()
        st.session_state.messages = []
        st.success("对话历史已清空")
        st.rerun()

# 显示聊天记录
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
        # 显示来源文档
        if "sources" in message and message["sources"]:
            with st.expander("📖 查看来源文档"):
                for idx, source in enumerate(message["sources"], 1):
                    st.markdown(f"**来源 {idx}:** {source['file']}")
                    st.markdown(f"*内容预览:* {source['content_preview']}")
                    st.markdown("---")

# 用户输入
if prompt := st.chat_input("请输入您的问题 (支持基于文档的专业问答和通用问答)..."):
    # 显示用户消息
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # 生成回答 (无需检查知识库,支持通用问答)
    with st.chat_message("assistant"):
        if st.session_state.vector_store_manager.vector_store is not None:
            status_msg = "🔍 正在检索知识库并生成回答..."
        else:
            status_msg = "💭 正在生成回答 (无相关文档)..."
        
        with st.spinner(status_msg):
            result = st.session_state.rag_chain.query(prompt)
            
            st.markdown(result["answer"])
            
            # 显示回答类型提示
            if result.get("has_context"):
                st.info("📚 此回答基于上传的企业文档")
            else:
                st.info("💡 此回答基于通用知识 (未找到相关文档)")
            
            # 显示来源文档
            if result["sources"]:
                with st.expander("📖 查看来源文档"):
                    for idx, source in enumerate(result["sources"], 1):
                        st.markdown(f"**来源 {idx}:** {source['file']}")
                        st.markdown(f"*内容预览:* {source['content_preview']}")
                        st.markdown("---")
            
            st.session_state.messages.append({
                "role": "assistant",
                "content": result["answer"],
                "sources": result["sources"]
            })

# 底部信息
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray;'>
        <p>基于 LangChain + RAG + FAISS 构建 | 企业级智能知识库问答系统</p>
    </div>
    """,
    unsafe_allow_html=True
)
