from typing import List
from langchain.docstore.document import Document
from PyPDF2 import PdfReader
from docx import Document as DocxDocument
import os


class DocumentLoader:
    """文档加载和解析器"""
    
    @staticmethod
    def load_pdf(file_path: str) -> List[Document]:
        """加载 PDF 文档"""
        try:
            reader = PdfReader(file_path)
            documents = []
            
            for page_num, page in enumerate(reader.pages):
                text = page.extract_text()
                if text.strip():
                    doc = Document(
                        page_content=text,
                        metadata={
                            "source": os.path.basename(file_path),
                            "page": page_num + 1,
                            "type": "pdf"
                        }
                    )
                    documents.append(doc)
            
            return documents
        except Exception as e:
            raise Exception(f"PDF 解析失败: {str(e)}")
    
    @staticmethod
    def load_word(file_path: str) -> List[Document]:
        """加载 Word 文档"""
        try:
            doc = DocxDocument(file_path)
            full_text = []
            
            for para in doc.paragraphs:
                if para.text.strip():
                    full_text.append(para.text)
            
            content = "\n".join(full_text)
            documents = [
                Document(
                    page_content=content,
                    metadata={
                        "source": os.path.basename(file_path),
                        "type": "word"
                    }
                )
            ]
            
            return documents
        except Exception as e:
            raise Exception(f"Word 解析失败: {str(e)}")
    
    @staticmethod
    def load_txt(file_path: str) -> List[Document]:
        """加载 TXT 文档"""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            documents = [
                Document(
                    page_content=content,
                    metadata={
                        "source": os.path.basename(file_path),
                        "type": "txt"
                    }
                )
            ]
            
            return documents
        except Exception as e:
            raise Exception(f"TXT 解析失败: {str(e)}")
    
    @classmethod
    def load_document(cls, file_path: str) -> List[Document]:
        """根据文件类型自动选择加载方式"""
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == ".pdf":
            return cls.load_pdf(file_path)
        elif ext in [".docx", ".doc"]:
            return cls.load_word(file_path)
        elif ext == ".txt":
            return cls.load_txt(file_path)
        else:
            raise ValueError(f"不支持的文件类型: {ext}")
