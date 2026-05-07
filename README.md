# 🤖 企业知识库智能问答系统

基于 **LangChain + RAG + FAISS** 构建的企业级智能文档问答系统,支持 PDF/Word/TXT 文档上传、智能检索、精准回答和溯源展示。

## ✨ 核心功能

- 📄 **多格式文档支持**: PDF、Word(.docx)、TXT
- 🔍 **智能语义检索**: 基于向量相似度搜索,理解问题语义
- 🤖 **RAG 检索增强生成**: 结合大模型生成精准答案
- 📖 **答案溯源**: 展示答案来源的具体文档段落,专业可信
- 💾 **本地向量库**: FAISS 本地存储,无需额外服务器
- 💬 **对话式交互**: 类 ChatGPT 的流畅对话体验
- 📚 **知识库管理**: 支持多次上传、累积知识、一键清空

## 🛠️ 技术栈

| 技术 | 说明 |
|------|------|
| **LangChain** | AI 流程编排框架 |
| **RAG** | 检索增强生成技术 |
| **FAISS** | Facebook 开源的本地向量数据库 |
| **OpenAI API** | 大语言模型 (支持 GPT-3.5/4) |
| **PyPDF2** | PDF 文档解析 |
| **python-docx** | Word 文档解析 |
| **Streamlit** | 快速构建 Web 界面 |

## 📦 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API Key

复制环境变量模板并填写你的 OpenAI API Key:

```bash
cp .env.example .env
```

编辑 `.env` 文件:

```env
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_API_BASE=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=text-embedding-ada-002
```

> 💡 **支持其他模型**: 如果你使用兼容 OpenAI API 的其他服务(如阿里云、百度智能云、本地部署的开源模型),只需修改 `OPENAI_API_BASE` 即可。

### 3. 启动应用

```bash
streamlit run main.py
```

浏览器会自动打开 `http://localhost:8501`,开始使用!

## 📖 使用流程

1. **上传文档**: 在左侧边栏上传 PDF/Word/TXT 文档
2. **等待处理**: 系统自动完成文档解析 → 文本分块 → 向量化存储
3. **开始提问**: 在主界面输入问题,像 ChatGPT 一样对话
4. **查看溯源**: 点击"查看来源文档",了解答案来自哪些文档段落

## 🏗️ 项目结构

```
企业知识库问答agent/
├── app/                          # 核心模块
│   ├── __init__.py
│   ├── document_loader.py        # 文档解析器 (PDF/Word/TXT)
│   ├── vector_store.py           # FAISS 向量库管理
│   └── rag_chain.py              # RAG 问答链
├── main.py                       # Streamlit Web 界面
├── config.py                     # 配置文件
├── requirements.txt              # Python 依赖
├── .env.example                  # 环境变量模板
└── README.md                     # 项目文档
```

## ⚙️ 配置说明

### 文档分块参数 (`.env`)

```env
CHUNK_SIZE=500          # 每个文本块的大小
CHUNK_OVERLAP=50        # 文本块之间的重叠
TOP_K_SIMILAR=3         # 检索时返回的最相似文档数
```

### 性能调优建议

- **文档较大**: 增大 `CHUNK_SIZE` 到 800-1000
- **需要更精确**: 减小 `CHUNK_SIZE` 到 300-400
- **回答更丰富**: 增大 `TOP_K_SIMILAR` 到 5-8
- **回答更快速**: 减小 `TOP_K_SIMILAR` 到 2-3

## 🔧 高级功能

### 支持国内大模型

修改 `.env` 文件:

```env
# 使用阿里云通义千问
OPENAI_API_BASE=https://dashscope.aliyuncs.com/compatible-mode/v1
OPENAI_MODEL=qwen-turbo

# 使用百度文心一言
OPENAI_API_BASE=https://qianfan.baidubce.com/v2
OPENAI_MODEL=eb-instant
```

### 清空知识库

在 Web 界面左侧边栏点击"🗑️ 清空知识库"按钮,或直接删除 `vectorstore/` 目录。

## 📝 注意事项

1. **API Key 安全**: 不要将 `.env` 文件提交到 Git 仓库
2. **首次使用**: 需要联网下载 OpenAI Embedding 模型
3. **文档格式**: 确保 PDF 是文本格式,扫描版 PDF 需要 OCR 处理
4. **向量库持久化**: 向量库保存在 `vectorstore/` 目录,重启应用会自动加载

## 🚀 后续优化方向

- [ ] 支持更多文档格式 (Excel, PowerPoint, Markdown)
- [ ] 添加文档管理界面 (查看、删除已上传文档)
- [ ] 支持多轮对话上下文
- [ ] 添加用户认证和权限管理
- [ ] 支持自定义 Embedding 模型 (本地部署)
- [ ] 添加回答质量评估和反馈机制
- [ ] 支持批量导入文档文件夹

## 📄 License

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request!

---

**基于 LangChain + RAG + FAISS 构建** | 让企业知识触手可及 🎯
