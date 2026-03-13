# 导入所需核心模块：网页加载、文本分割、向量存储、提示词模板
from langchain_community.document_loaders import WebBaseLoader  # 网页文档加载器
from langchain_text_splitters import RecursiveCharacterTextSplitter  # 递归文本分割器
from base_client import get_langchain_embedding, get_langchain_llm  # 自定义的嵌入/LLM获取函数
from langchain_core.vectorstores import InMemoryVectorStore  # 内存型向量存储（测试用）
from langchain_core.prompts import ChatPromptTemplate  # 对话提示词模板

# 加载网页文档; 加载指定微博文章的网页内容（返回Document对象列表）
loader = WebBaseLoader(
    web_path="https://weibo.com/ttarticle/p/show?id=2309405234158410006567"
)
docs = loader.load()  # 执行加载，docs为包含网页文本的Document列表

# 文本分片处理; 初始化递归文本分割器
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=400,  # 每个分片最大字符数
    chunk_overlap=200  # 分片间重叠字符数（保持上下文连贯）
)
all_splits = text_splitter.split_documents(docs)  # 对加载的文档进行分片

# 初始化嵌入模型 & 向量存储; 获取OpenAI的text-embedding-3-small嵌入模型
embeddings = get_langchain_embedding("text-embedding-3-small")
# 初始化内存型向量存储（仅用于测试，重启后数据丢失）
vector_store = InMemoryVectorStore(embeddings)
vector_store.add_documents(all_splits)  # 将分片后的文档转为向量并存入向量库

question = "TGA年度最佳电子竞技游戏"  # 用户查询问题
# 检索相关文档; 基于语义相似度检索向量库中最相关的文档（默认返回4个）
retrieved_docs = vector_store.similarity_search(question)
# 拼接检索到的文档内容，作为LLM回答的上下文
document_content = "\n\n".join(doc.page_content for doc in retrieved_docs)

prompt_template = ChatPromptTemplate.from_template("""
请熟读已知信息： {documents}

回答用户问题： {question}
""")
llm = get_langchain_llm("mimo-v2-flash")
result = llm.invoke(prompt_template.format(documents=document_content, question=question))
print(result.content)
