from typing import List
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain.docstore.document import Document
import os
import config

# 根据配置选择 Embedding 实现
if "dashscope" in config.EMBEDDING_API_BASE.lower():
    # 使用阿里云 DashScope
    from .dashscope_embeddings import DashScopeEmbeddings
    print("使用阿里云 DashScope Embedding")
    EmbeddingsClass = DashScopeEmbeddings
else:
    # 使用 OpenAI 兼容接口
    from langchain_openai import OpenAIEmbeddings
    print("使用 OpenAI 兼容 Embedding")
    EmbeddingsClass = OpenAIEmbeddings


class VectorStoreManager:
    """向量库管理器 - 使用 FAISS"""
    
    def __init__(self):
        # 根据配置初始化 Embedding
        if "dashscope" in config.EMBEDDING_API_BASE.lower():
            self.embeddings = EmbeddingsClass()
        else:
            self.embeddings = EmbeddingsClass(
                model=config.EMBEDDING_MODEL,
                openai_api_key=config.EMBEDDING_API_KEY,
                openai_api_base=config.EMBEDDING_API_BASE
            )
        self.vector_store = None
        self.vector_store_path = config.VECTOR_STORE_PATH
        
        # 创建向量库目录
        os.makedirs(self.vector_store_path, exist_ok=True)
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """文档分块"""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE,
            chunk_overlap=config.CHUNK_OVERLAP,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        
        chunks = text_splitter.split_documents(documents)
        print(f"文档已切分为 {len(chunks)} 个块")
        return chunks
    
    def create_vector_store(self, documents: List[Document]):
        """创建向量库"""
        print("正在向量化文档...")
        self.vector_store = FAISS.from_documents(
            documents=documents,
            embedding=self.embeddings
        )
        print("向量库创建完成")
    
    def save_vector_store(self):
        """保存向量库到本地"""
        if self.vector_store:
            self.vector_store.save_local(self.vector_store_path)
            print(f"向量库已保存到 {self.vector_store_path}")
    
    def load_vector_store(self):
        """从本地加载向量库"""
        # 检查向量库文件是否存在
        index_path = os.path.join(self.vector_store_path, "index.faiss")
        if not os.path.exists(index_path):
            print(f"向量库文件不存在: {index_path}")
            return False
        
        try:
            self.vector_store = FAISS.load_local(
                folder_path=self.vector_store_path,
                embeddings=self.embeddings,
                allow_dangerous_deserialization=True
            )
            print(f"向量库已从 {self.vector_store_path} 加载")
            return True
        except Exception as e:
            print(f"加载向量库失败: {str(e)}")
            return False
    
    def add_documents(self, documents: List[Document]):
        """添加新文档到向量库"""
        try:
            if self.vector_store is None:
                # 如果向量库不存在,先加载
                if not self.load_vector_store():
                    # 加载失败,创建新的
                    print("正在创建新的向量库...")
                    print(f"文档数量: {len(documents)}")
                    print(f"Embedding 模型: {config.EMBEDDING_MODEL}")
                    print(f"Embedding API: {config.EMBEDDING_API_BASE}")
                    
                    self.vector_store = FAISS.from_documents(
                        documents=documents,
                        embedding=self.embeddings
                    )
                    print("向量化完成,正在保存...")
                    self.save_vector_store()
                    print("向量库保存成功")
                    return
            else:
                # 添加到现有向量库
                print("正在添加到现有向量库...")
                self.vector_store.add_documents(documents)
                self.save_vector_store()
                print(f"已添加 {len(documents)} 个文档到向量库")
        except Exception as e:
            print(f"向量化失败: {str(e)}")
            import traceback
            traceback.print_exc()
            raise Exception(f"文档向量化失败: {str(e)}")
    
    def similarity_search(self, query: str, k: int = None):
        """相似度搜索"""
        if self.vector_store is None:
            if not self.load_vector_store():
                raise Exception("向量库未初始化,请先上传文档")
        
        k = k or config.TOP_K_SIMILAR
        results = self.vector_store.similarity_search(query, k=k)
        return results
    
    def get_vector_store(self):
        """获取向量库实例"""
        if self.vector_store is None:
            if not self.load_vector_store():
                raise Exception("向量库未初始化,请先上传文档")
        return self.vector_store
