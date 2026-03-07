from langchain_classic.chains.conversation.base import ConversationChain
from langchain_classic.memory import ConversationSummaryMemory

from base_client import get_langchain_llm

llm = get_langchain_llm("mimo-v2-flash")

# 初始化摘要记忆
# llm=llm_model: 必须传入一个 LLM 用于执行总结任务
# return_messages=True: 返回消息格式
memory = ConversationSummaryMemory(
    llm=llm,
    return_messages=True,
    memory_key="history"  # 默认键名，对应 Prompt 中的 {history}
)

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
# 可以直接查看当前内存中存储的摘要字符串
print("\n--- 当前记忆摘要 ---")
print(memory.buffer)
