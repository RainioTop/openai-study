import random
import re

from langchain_openai import ChatOpenAI
from base_client import BASE_URL, API_KEY
from langchain.messages import HumanMessage
from langchain_core.utils import convert_to_secret_str

# 它需要消息列表，可以区分系统指令、用户输入和 AI 回复。
llm = ChatOpenAI(
    api_key=convert_to_secret_str(API_KEY),
    base_url=BASE_URL,
    model="mimo-v2-flash"
)

result = llm.invoke([HumanMessage("Python快排完整代码,def quick_sort(arr),无需解释/示例/main函数")])
print(result)
"""
content = '```python\ndef quick_sort(arr):\n    if len(arr) <= 1:\n        return arr\n    pivot = arr[0]\n    left = [x for x in arr[1:] if x <= pivot]\n    right = [x for x in arr[1:] if x > pivot]\n    return quick_sort(left) + [pivot] + quick_sort(right)\n```'
additional_kwargs = {'refusal': None}
response_metadata = {
    'token_usage': {
        'completion_tokens': 79,
        'prompt_tokens': 44,
        'total_tokens': 123,
        'completion_tokens_details': None,
        'prompt_tokens_details': {'audio_tokens': None, 'cached_tokens': 0},
        'reasoning_tokens': 0,
        'input_tokens_details': {'cached_tokens': 0},
        'output_tokens': 79,
        'input_tokens': 44
    },
    'model_provider': 'openai',
    'model_name': 'mimo-v2-flash',
    'system_fingerprint': None,
    'id': '86f2e675b2fb46b3881778765bc961de',
    'finish_reason': 'stop',
    'logprobs': None
}
id = 'lc_run--019cc660-f2b2-7313-8143-83faedd12bf3-0'
tool_calls = []
invalid_tool_calls = []
usage_metadata = {
    'input_tokens': 44,
    'output_tokens': 79,
    'total_tokens': 123,
    'input_token_details': {'cache_read': 0},
    'output_token_details': {}
}
"""

code_block = result.content.strip()
# 正则提取 markdown 代码块中的纯代码内容（支持 python/py 标识，跨行匹配）
match = re.search(r'```(?:python|py)?\s*\n(.*?)```', code_block, re.DOTALL)
if match:
    code_block = match.group(1).strip()
print(code_block)

# 使用独立命名空间执行代码，避免污染全局环境
namespace = {}
exec(code_block, namespace)
# 从执行后的命名空间中获取定义的函数
quick_sort = namespace["quick_sort"]

# 验证代码正确性
test_data = [random.randint(0, 100) for _ in range(random.randint(10, 20))]
result = quick_sort(test_data)
# 验证排序正确性（与内置 sorted 对比）
assert result == sorted(test_data), "排序结果错误"
print(f"测试通过, 输入:{test_data}， 输出:{result}")
