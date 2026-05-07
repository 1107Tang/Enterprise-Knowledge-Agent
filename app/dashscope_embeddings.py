from typing import List
import dashscope
from langchain_core.embeddings import Embeddings
import config


class DashScopeEmbeddings(Embeddings):
    """阿里云 DashScope Embedding 实现"""
    
    def __init__(self):
        dashscope.api_key = config.EMBEDDING_API_KEY
        self.model = config.EMBEDDING_MODEL
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """为文档列表生成 embeddings"""
        embeddings = []
        for text in texts:
            response = dashscope.TextEmbedding.call(
                model=self.model,
                input=text
            )
            if response.status_code == 200:
                embedding = response.output['embeddings'][0]['embedding']
                embeddings.append(embedding)
            else:
                raise Exception(f"Embedding 失败: {response.message}")
        return embeddings
    
    def embed_query(self, text: str) -> List[float]:
        """为单个查询生成 embedding"""
        response = dashscope.TextEmbedding.call(
            model=self.model,
            input=text
        )
        if response.status_code == 200:
            return response.output['embeddings'][0]['embedding']
        else:
            raise Exception(f"Embedding 失败: {response.message}")
