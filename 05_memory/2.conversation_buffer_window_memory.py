from langchain_classic.chains.conversation.base import ConversationChain
from langchain_classic.memory import ConversationBufferWindowMemory

from base_client import get_langchain_llm

llm = get_langchain_llm("mimo-v2-flash")

# 初始化对话记忆组件
# k=2: 表示记忆窗口大小为 2，即只保留最近的 2 轮对话历史
# return_messages=True: 记忆返回格式为消息对象列表
# 注意：当对话超过 2 轮后，最早的对话内容将被移出记忆窗口
memory = ConversationBufferWindowMemory(k=2, return_messages=True)

conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True
)

# --- 第 1 轮：建立初始上下文 ---
conversation.predict(input="你好，我叫小明，我喜欢牡丹。")
# --- 第 3 轮：更新部分信息 ---
conversation.predict(input="你知道苹果有什么营养吗？")
# --- 第 3 轮：更新部分信息 ---
conversation.predict(input="你好，我叫小明，我喜欢苹果。")
# --- 第 4 轮：记忆检索测试 ---
response = conversation.predict(input="我叫什么名字？我喜欢什么花？")
print(f"AI 回答：{response}")
