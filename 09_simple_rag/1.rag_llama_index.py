from llama_index.embeddings.openai_like import OpenAILikeEmbedding
from llama_index.llms.openai_like import OpenAILike
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

# 导入自定义的接口密钥和基础地址（需自行在base_client.py中定义）
from base_client import API_KEY, BASE_URL

# LLM配置（适配第三方OpenAI兼容接口）
LLM_CONFIG = {
    "model": "gemini-2.5-flash",  # 第三方接口支持的模型名
    "api_base": BASE_URL,         # 接口地址
    "api_key": API_KEY,           # 接口密钥（无则填任意字符串）
    "is_chat_model": True,        # 关键：第三方接口几乎都是chat模型，必须设为True
    "context_window": 128000,     # 模型上下文窗口大小
    "temperature": 0.1,           # 回答温度（越低越精准）
    "max_tokens": 1024,           # 最大生成token数
}

# 嵌入模型配置（用于文本向量化）
EMBEDDING_CONFIG = {
    "model_name": "text-embedding-3-small",
    "api_key": API_KEY,
    "api_base": BASE_URL
}

# 初始化LLM和嵌入模型
llm = OpenAILike(**LLM_CONFIG)
embed_model = OpenAILikeEmbedding(**EMBEDDING_CONFIG)

# 读取data目录下的所有文档（需确保该目录存在并放入待检索文档）
documents = SimpleDirectoryReader("data").load_data()

# 基于文档构建向量索引（文本→向量存储）
index = VectorStoreIndex.from_documents(
    documents=documents,
    llm=llm,
    embed_model=embed_model
)

# 创建查询引擎（similarity_top_k：检索最相似的3个文档片段）
query_engine = index.as_query_engine(
    llm=llm,
    similarity_top_k=3
)

# 执行查询并输出结果
response = query_engine.query("TGA年度游戏提名是什么？")
print(response)