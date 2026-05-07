from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.schema import SystemMessage, HumanMessage, AIMessage
from langchain_community.vectorstores import FAISS
from .vector_store import VectorStoreManager
import config
from typing import List, Dict


class RAGChain:
    """智能 RAG 问答链 - 支持文档检索 + 通用问答 + 多轮对话"""
    
    def __init__(self, vector_store_manager: VectorStoreManager):
        self.vector_store_manager = vector_store_manager
        
        # 初始化大模型
        self.llm = ChatOpenAI(
            model=config.OPENAI_MODEL,
            openai_api_key=config.OPENAI_API_KEY,
            openai_api_base=config.OPENAI_API_BASE,
            temperature=0.7,
            max_tokens=2000
        )
        
        # 对话历史 (支持多轮对话)
        self.conversation_history: List = []
        
        # 自定义 Prompt - 更灵活
        self.qa_prompt = PromptTemplate(
            template="""你是一个智能助手,具有两大能力:
1. 基于企业文档的专业问答
2. 通用知识问答

当前对话历史:
{conversation_history}

参考文档 (如果为空则表示没有相关文档):
{context}

用户问题: {question}

请遵循以下规则:
1. 如果有参考文档,优先基于文档内容回答,并标注来源
2. 如果文档中没有相关信息,使用你自己的知识回答
3. 回答要准确、专业、有条理
4. 如果是基于文档回答,末尾标注: 📚 来源: [文件名]
5. 如果是基于自己知识回答,末尾标注: 💡 基于通用知识
6. 保持对话的连贯性,参考历史对话

回答:""",
            input_variables=["conversation_history", "context", "question"]
        )
    
    def query(self, question: str) -> dict:
        """执行智能问答"""
        try:
            # 1. 尝试从文档库检索相关内容
            context = ""
            sources = []
            
            try:
                if self.vector_store_manager.vector_store is not None:
                    # 执行相似度搜索
                    docs = self.vector_store_manager.similarity_search(question)
                    
                    if docs and len(docs) > 0:
                        # 组合检索到的文档
                        context_parts = []
                        for doc in docs:
                            context_parts.append(doc.page_content)
                            sources.append({
                                "file": doc.metadata.get("source", "未知"),
                                "content_preview": doc.page_content[:200] + "...",
                                "metadata": doc.metadata
                            })
                        
                        context = "\n\n---\n\n".join(context_parts)
                        print(f"检索到 {len(docs)} 个相关文档片段")
            except Exception as e:
                print(f"文档检索失败 (将使用通用问答): {str(e)}")
            
            # 2. 构建对话历史
            if len(self.conversation_history) > 0:
                conversation_history = "\n".join([f"- {msg}" for msg in self.conversation_history[-6:]])
            else:
                conversation_history = "(新对话)"
            
            # 3. 调用大模型生成回答
            prompt = self.qa_prompt.format(
                conversation_history=conversation_history,
                context=context if context else "(无相关文档)",
                question=question
            )
            
            response = self.llm.invoke(prompt)
            answer = response.content
            
            # 4. 更新对话历史
            self.conversation_history.append(f"用户: {question}")
            self.conversation_history.append(f"助手: {answer[:200]}...")
            
            # 保持历史在合理长度
            if len(self.conversation_history) > 10:
                self.conversation_history = self.conversation_history[-10:]
            
            return {
                "answer": answer,
                "sources": sources,
                "question": question,
                "has_context": bool(context)
            }
            
        except Exception as e:
            print(f"问答失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return {
                "answer": f"抱歉,回答时出现错误: {str(e)}",
                "sources": [],
                "question": question,
                "has_context": False
            }
    
    def clear_history(self):
        """清空对话历史"""
        self.conversation_history = []
        print("对话历史已清空")
    
    def get_chain_info(self) -> dict:
        """获取问答链信息"""
        return {
            "model": config.OPENAI_MODEL,
            "embedding_model": config.EMBEDDING_MODEL,
            "chunk_size": config.CHUNK_SIZE,
            "top_k": config.TOP_K_SIMILAR,
            "conversation_turns": len(self.conversation_history) // 2
        }
