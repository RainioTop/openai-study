from datetime import datetime

from langchain_openai import ChatOpenAI
from base_client import BASE_URL, API_KEY
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.utils import convert_to_secret_str

# 方式一：from_template - 单轮简单对话（快捷方式）； 适用场景：简单的单次问答，不需要系统指令或对话历史
# 特点：默认只创建一条 human 消息，写法简洁； 局限：无法添加 system 角色或多轮对话历史
simple_prompt = ChatPromptTemplate.from_template("{user_input}")
simple_messages = simple_prompt.format_prompt(user_input="What's today?")
print(simple_messages)
"""
messages=[HumanMessage(content="What's today?", additional_kwargs={}, response_metadata={})]
"""

# 方式二：from_messages - 多轮复杂对话（完整控制）; 适用场景：需要系统指令、对话历史、Few-Shot 示例的复杂场景
# 特点：可混合 system/human/ai 多种角色，灵活定义对话结构; 优势：支持多变量注入，适合生产环境
conversation_prompt = ChatPromptTemplate.from_messages([
    ("system", "Current time: {now_time}. You are a helpful assistant."),
    ("human", "Hello"),
    ("ai", "Hi! How can I help?"),
    ("human", "{user_input}"),
])
conversation_messages = conversation_prompt.format_messages(
    now_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    user_input="What's today?"
)
print(conversation_messages)
"""
[
    SystemMessage(
        content='Current time: 2026-03-07 12:24:53. You are a helpful assistant.',
        additional_kwargs={},
        response_metadata={}
    ),
    HumanMessage(
        content='Hello',
        additional_kwargs={},
        response_metadata={}
    ),
    AIMessage(
        content='Hi! How can I help?',
        additional_kwargs={},
        response_metadata={},
        tool_calls=[],
        invalid_tool_calls=[]
    ),
    HumanMessage(
        content="What's today?",
        additional_kwargs={},
        response_metadata={}
    )
]
"""

llm = ChatOpenAI(
    api_key=convert_to_secret_str(API_KEY),
    base_url=BASE_URL,
    model="mimo-v2-flash"
)
result = llm.invoke(conversation_messages)
print(result.content)
