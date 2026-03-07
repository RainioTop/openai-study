from langchain_classic.chains.conversation.base import ConversationChain
from langchain_classic.memory import ConversationBufferMemory

from base_client import get_langchain_llm  # 你的LLM客户端

# 初始化模型和记忆
llm = get_langchain_llm("mimo-v2-flash")
memory = ConversationBufferMemory(
    memory_key="history",  # 记忆变量名，需与prompt中的{history}对应
    return_messages=True,  # 返回消息对象（推荐用于聊天模型）
    human_prefix="用户",  # 自定义用户前缀
    ai_prefix="助手"  # 自定义AI前缀
)

# ConversationChain 是 LangChain 框架中专门用于构建多轮对话应用的核心链（Chain）
conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True
)

# 多轮对话示例
print(conversation.predict(input="牛顿第二定律是什么？"))
print(conversation.predict(input="能举个例子吗？"))  # 会自动携带上一轮历史
