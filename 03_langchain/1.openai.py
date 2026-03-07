from langchain_openai import OpenAI
from base_client import BASE_URL, API_KEY
from langchain_core.utils import convert_to_secret_str

# 它只需要一个字符串 prompt, 类似于传统的文本生成。不建议使用， 仅部分模型支持
llm = OpenAI(
    api_key=convert_to_secret_str(API_KEY),
    base_url=BASE_URL,
    model="gpt-5-2025-08-07"
)

result = llm.invoke("Hello, how are you?")
print(result)
"""
Hi! I’m doing well, thanks for asking. How can I help you today?
"""
