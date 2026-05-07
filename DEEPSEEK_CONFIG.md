# DeepSeek 配置指南

## 快速开始

### 1. 获取 DeepSeek API Key

1. 访问 [DeepSeek 开放平台](https://platform.deepseek.com/)
2. 注册账号并登录
3. 在控制台获取 API Key

### 2. 配置环境变量

编辑 `.env` 文件:

```env
# DeepSeek API 配置 (用于对话)
OPENAI_API_KEY=sk-your-deepseek-key-here
OPENAI_API_BASE=https://api.deepseek.com/v1
OPENAI_MODEL=deepseek-chat

# Embedding API 配置 (用于文档向量化)
# ⚠️ 重要: DeepSeek 目前不支持 Embedding 模型
# 需要使用 OpenAI 或其他支持 Embedding 的服务
EMBEDDING_API_KEY=sk-your-openai-key-here
EMBEDDING_API_BASE=https://api.openai.com/v1
EMBEDDING_MODEL=text-embedding-ada-002
```

### 3. 可用模型

DeepSeek 支持的模型:
- `deepseek-chat` - 对话模型 (推荐)
- `deepseek-coder` - 代码专用模型

### 4. 价格参考

DeepSeek API 价格 (2024年):
- 输入: ¥0.001/1K tokens
- 输出: ¥0.002/1K tokens
- 相比 OpenAI GPT-3.5 便宜约 10 倍!

## Embedding 模型配置方案

由于 DeepSeek 不支持 Embedding 模型,你有以下选择:

### 方案 1: 使用 OpenAI Embedding (推荐)

```env
# 对话使用 DeepSeek
OPENAI_API_KEY=sk-deepseek-key
OPENAI_API_BASE=https://api.deepseek.com/v1
OPENAI_MODEL=deepseek-chat

# Embedding 使用 OpenAI
EMBEDDING_API_KEY=sk-openai-key
EMBEDDING_API_BASE=https://api.openai.com/v1
EMBEDDING_MODEL=text-embedding-ada-002
```

**优点**: 质量好,稳定可靠  
**成本**: 约 $0.0001/1K tokens (很低)

### 方案 2: 使用阿里云 Embedding

```env
# 对话使用 DeepSeek
OPENAI_API_KEY=sk-deepseek-key
OPENAI_API_BASE=https://api.deepseek.com/v1
OPENAI_MODEL=deepseek-chat

# Embedding 使用阿里云
EMBEDDING_API_KEY=your-dashscope-key
EMBEDDING_API_BASE=https://dashscope.aliyuncs.com/compatible-mode/v1
EMBEDDING_MODEL=text-embedding-v2
```

**优点**: 国内访问快,支持中文好  
**成本**: 约 ¥0.0007/1K tokens

### 方案 3: 使用百度文心 Embedding

```env
EMBEDDING_API_KEY=your-baidu-key
EMBEDDING_API_BASE=https://qianfan.baidubce.com/v2
EMBEDDING_MODEL=embedding-v1
```

### 方案 4: 使用本地 Embedding (免费)

如果你想完全免费,可以使用本地 Embedding 模型:

```bash
# 安装 sentence-transformers
pip install sentence-transformers
```

然后修改代码使用本地模型 (需要额外开发)。

## 完整配置示例

```env
# ==================== 对话模型配置 ====================
# 使用 DeepSeek (推荐,性价比高)
OPENAI_API_KEY=sk-deepseek-abc123xyz
OPENAI_API_BASE=https://api.deepseek.com/v1
OPENAI_MODEL=deepseek-chat

# ==================== Embedding 模型配置 ====================
# 使用 OpenAI (质量好)
EMBEDDING_API_KEY=sk-openai-def456uvw
EMBEDDING_API_BASE=https://api.openai.com/v1
EMBEDDING_MODEL=text-embedding-ada-002

# ==================== 文档处理配置 ====================
CHUNK_SIZE=500          # 每块字数
CHUNK_OVERLAP=50        # 块间重叠
TOP_K_SIMILAR=3         # 检索相关文档数
```

## 常见问题

### Q1: 能不能只用 DeepSeek,不用其他服务?

**答**: 目前不行。DeepSeek 不支持 Embedding 模型,文档向量化必须使用其他服务。

### Q2: 成本大概是多少?

**答**: 以 100 页文档为例:
- Embedding (OpenAI): 约 $0.01 (一次性的)
- 对话 (DeepSeek): 约 ¥0.01/次提问
- **总成本非常低!**

### Q3: DeepSeek 和 OpenAI 哪个更好?

**答**: 
- **DeepSeek**: 性价比极高,中文理解好,适合企业应用
- **OpenAI**: 质量略好,但成本高 10 倍

### Q4: 如何测试 API 是否配置成功?

**答**: 启动应用后,上传一个小文档并提问,如果能正常回答说明配置成功。

## 切换回 OpenAI

如果想切换回纯 OpenAI 方案:

```env
OPENAI_API_KEY=sk-openai-key
OPENAI_API_BASE=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo

# Embedding 使用相同的配置
EMBEDDING_API_KEY=sk-openai-key
EMBEDDING_API_BASE=https://api.openai.com/v1
EMBEDDING_MODEL=text-embedding-ada-002
```

## 技术支持

- DeepSeek 官方文档: https://platform.deepseek.com/docs
- 项目 Issues: 提交问题获取帮助

---

**提示**: 首次使用建议先用小文档测试,确认配置正确后再上传大文档。
