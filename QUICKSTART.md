# 🚀 快速开始指南

## 项目介绍
这是一个基于 **LangChain + RAG + FAISS** 构建的企业级智能知识库问答系统,类似于企业版 ChatGPT。

### 核心功能
✅ 支持 PDF/Word/TXT 文档上传  
✅ 自动文档解析和智能分块  
✅ 向量化语义检索(非关键词匹配)  
✅ 大模型精准回答+答案溯源  
✅ 本地 FAISS 向量库,无需额外服务器  
✅ 对话式交互界面,类 ChatGPT 体验  

---

## 安装步骤

### 1️⃣ 安装 Python 依赖
```bash
pip install -r requirements.txt
```

### 2️⃣ 配置 API Key
编辑 `.env` 文件,填写你的大模型 API 配置:

```env
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_API_BASE=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=text-embedding-ada-002
```

#### 💡 支持的模型服务

**OpenAI (默认)**
```env
OPENAI_API_BASE=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo
```

**阿里云通义千问**
```env
OPENAI_API_BASE=https://dashscope.aliyuncs.com/compatible-mode/v1
OPENAI_MODEL=qwen-turbo
```

**百度文心一言**
```env
OPENAI_API_BASE=https://qianfan.baidubce.com/v2
OPENAI_MODEL=eb-instant
```

**本地部署模型 (如 Ollama)**
```env
OPENAI_API_BASE=http://localhost:11434/v1
OPENAI_MODEL=llama3
```

---

## 启动应用

```bash
python -m streamlit run main.py
```

浏览器会自动打开 `http://localhost:8502`,即可开始使用!

---

## 使用流程

### 📤 第一步:上传文档
1. 在左侧边栏点击"选择文件"
2. 上传 PDF/Word/TXT 文档(支持批量上传)
3. 点击"🚀 开始处理文档"按钮

### ⚙️ 第二步:等待处理
系统自动完成:
- 📄 文档解析(提取文本)
- ✂️ 智能分块(500字/块)
- 🔢 向量化存储(语义理解)

### 💬 第三步:开始提问
在主界面输入问题,如:
- "公司的请假流程是什么?"
- "产品A的技术架构有哪些特点?"
- "项目B的预算分配情况?"

### 📖 第四步:查看溯源
点击"📖 查看来源文档",可以看到:
- 答案来自哪个文件
- 具体引用的段落内容
- 文档元信息(页码等)

---

## 配置调优

编辑 `.env` 文件中的参数:

```env
# 文档分块大小
CHUNK_SIZE=500          # 每块字数(300-1000)
CHUNK_OVERLAP=50        # 块间重叠字数(30-100)

# 检索参数
TOP_K_SIMILAR=3         # 检索相关文档数(2-8)
```

### 调优建议

| 场景 | CHUNK_SIZE | TOP_K | 说明 |
|------|-----------|-------|------|
| 技术文档 | 300-400 | 5-8 | 精确引用 |
| 规章制度 | 500-600 | 3-5 | 平衡性能 |
| 产品手册 | 800-1000 | 2-3 | 快速回答 |

---

## 常见问题

### Q1: 如何清空知识库?
在左侧边栏点击"🗑️ 清空知识库"按钮,或直接删除 `vectorstore/` 文件夹。

### Q2: 支持哪些文档格式?
- ✅ PDF (文本型,非扫描版)
- ✅ Word (.docx)
- ✅ TXT (UTF-8 编码)

### Q3: 扫描版 PDF 怎么办?
需要先使用 OCR 工具(如 Adobe Acrobat、Tesseract)转换为文本型 PDF。

### Q4: 向量库占用多少空间?
大约每 1000 页文档占用 50-100MB 空间。

### Q5: 重启后需要重新上传吗?
不需要!向量库持久化保存在 `vectorstore/` 目录,重启自动加载。

### Q6: 能否在内网使用?
可以!只需使用本地部署的大模型(如 Ollama、vLLM),无需外网。

---

## 项目结构

```
企业知识库问答agent/
├── app/                          # 核心模块
│   ├── __init__.py
│   ├── document_loader.py        # 文档解析器
│   ├── vector_store.py           # FAISS 向量库
│   └── rag_chain.py              # RAG 问答链
├── main.py                       # Streamlit Web 界面
├── config.py                     # 配置管理
├── requirements.txt              # Python 依赖
├── .env                          # 环境变量(勿提交)
├── .env.example                  # 环境变量模板
└── vectorstore/                  # 向量库数据(自动生成)
```

---

## 技术架构

```
用户上传文档
    ↓
文档解析 (PyPDF2/python-docx)
    ↓
文本分块 (RecursiveCharacterTextSplitter)
    ↓
向量化 (OpenAI Embedding)
    ↓
FAISS 向量库存储
    ↓
用户提问
    ↓
语义检索 (Similarity Search)
    ↓
Prompt 构建 (检索内容 + 问题)
    ↓
大模型生成回答 (GPT/Qwen/文心)
    ↓
返回答案 + 来源溯源
```

---

## 下一步优化

- [ ] 支持更多格式 (Excel, PPT, Markdown)
- [ ] 文档管理界面 (查看/删除已上传文档)
- [ ] 多轮对话上下文
- [ ] 用户权限管理
- [ ] 回答质量评分
- [ ] 批量导入文件夹
- [ ] Docker 部署支持

---

**有问题?** 欢迎查看 [README.md](README.md) 或提交 Issue!
