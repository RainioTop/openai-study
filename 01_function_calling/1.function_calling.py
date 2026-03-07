import json
import requests

from base_client import client


def get_weather(city):
    return requests.get("https://uapis.cn/api/v1/misc/weather?city=" + city).text


# GPT可调用函数描述列表（遵循OpenAI Function Calling规范）
functions = [
    {
        "name": "get_weather",  # 函数名（需与实际执行的函数名完全一致）
        "description": "根据城市名称获取该城市的实时天气信息",  # 函数功能描述（GPT据此判断是否调用该函数）
        "parameters": {
            "type": "object",
            "properties": {
                "city": {  # 必传参数：城市名称
                    "type": "string",
                    "description": "城市名称，如北京、上海、广州"
                }
            },
            "required": ["city"]  # 必传参数列表
        }
    }
]

# 不使用Function Calling
# response = client.chat.completions.create(
#     model="deepseek-v3.2",
#     messages=[{"role": "user", "content": "今天天气怎么样？"}],
# )
# print(response.choices[0].message.content)
"""
ChatCompletion(
    id='chatcmpl-53fae580-1601-91ad-b862-d84d28985f13',
    choices=[
        Choice(
            finish_reason='stop',
            index=0,
            logprobs=None,
            message=ChatCompletionMessage(
                content='您好！我无法直接获取实时天气信息，因为我的知识截止于2024年7月，且不具备实时联网功能。不过，您可以通过以下方式快速查询天气：\n\n1. **手机快捷查询**：  \n   - 对智能手机说“嘿 Siri/小爱同学，今天天气如何？”或直接打开天气应用。  \n   - 在微信搜索框输入“城市名+天气”（如“北京天气”）。\n\n2. **常用天气平台**：  \n   - 中国天气网（www.weather.com.cn）  \n   - 手机自带天气应用（如苹果天气、墨迹天气等）\n\n3. **搜索引擎**：  \n   在百度、谷歌等搜索“天气”或“城市名+天气”，通常会直接显示实时天气卡片。\n\n**温馨提示**：如果您告知所在城市，我可以结合近期气候特点为您提供生活建议（如穿衣、出行提示）哦！ 🌤️',
                refusal=None,
                role='assistant',
                annotations=None,
                audio=None,
                function_call=None,
                tool_calls=None
            )
        )
    ],
    created=1772776979,
    model='deepseek-v3.2',
    object='chat.completion',
    service_tier=None,
    system_fingerprint=None,
    usage=CompletionUsage(
        completion_tokens=193,
        prompt_tokens=8,
        total_tokens=201,
        completion_tokens_details=None,
        prompt_tokens_details=PromptTokensDetails(audio_tokens=None, cached_tokens=0)
    )
)
"""

# 自动判断是否使用Function Calling, 但是上下文不完整
# response = client.chat.completions.create(
#     model="deepseek-v3.2",
#     messages=[{"role": "user", "content": "今天天气怎么样？"}],
#     functions=functions,  # 告诉模型可用的函数列表
#     function_call="auto"  # 让模型自动判断是否调用函数（可选：none=>不调用，{"name":"get_weather"}=>强制调用指定函数）
# )
# print(response.choices[0].message.content)
"""
ChatCompletion(
    id='chatcmpl-e30888dc-d10c-9835-8c5f-f9e2f459f789',
    choices=[
        Choice(
            finish_reason='stop',
            index=0,
            logprobs=None,
            message=ChatCompletionMessage(
                content='我需要知道您想查询哪个城市的天气信息，才能为您提供准确的天气情况。请告诉我您想了解哪个城市的天气？',
                refusal=None,
                role='assistant',
                annotations=None,
                audio=None,
                function_call=None,
                tool_calls=None
            )
        )
    ],
    created=1772777226,
    model='deepseek-v3.2',
    object='chat.completion',
    service_tier=None,
    system_fingerprint=None,
    usage=CompletionUsage(
        completion_tokens=26,
        prompt_tokens=320,
        total_tokens=346,
        completion_tokens_details=None,
        prompt_tokens_details=PromptTokensDetails(audio_tokens=None, cached_tokens=192)
    )
)
"""

# 强制调用指定函数, 但是上下文不完整
# response = client.chat.completions.create(
#     model="deepseek-v3.2",
#     messages=[{"role": "user", "content": "今天天气怎么样？"}],
#     functions=functions,
#     function_call={"name": "get_weather"}
# )
# print(response.choices[0].message.content)
"""
ChatCompletion(
    id='chatcmpl-1daf5b13-3174-9cb7-818b-c984054f8334',
    choices=[
        Choice(
            finish_reason='stop',
            index=0,
            logprobs=None,
            message=ChatCompletionMessage(
                content='我需要知道您想查询哪个城市的天气信息，才能为您提供准确的天气情况。请告诉我您想了解哪个城市的天气？',
                refusal=None,
                role='assistant',
                annotations=None,
                audio=None,
                function_call=None,
                tool_calls=None
            )
        )
    ],
    created=1772777365,
    model='deepseek-v3.2',
    object='chat.completion',
    service_tier=None,
    system_fingerprint=None,
    usage=CompletionUsage(
        completion_tokens=26,
        prompt_tokens=320,
        total_tokens=346,
        completion_tokens_details=None,
        prompt_tokens_details=PromptTokensDetails(audio_tokens=None, cached_tokens=192)
    )
)
"""

# 自动判断是否使用Function Calling
response = client.chat.completions.create(
    model="deepseek-v3.2",
    messages=[
        {"role": "user", "content": "今天天气怎么样？"},
        {"role": "assistant",
         "content": "我需要知道您想查询哪个城市的天气信息，才能为您提供准确的天气情况。请告诉我您想了解哪个城市的天气？"},
        {"role": "user", "content": "我想知道北京的天气。"}
    ],
    functions=functions,
    function_call="auto"
)
if response.choices[0].finish_reason == 'tool_calls':
    params = json.loads(response.choices[0].message.tool_calls[0].function.arguments)
    print(get_weather(**params))
else:
    print(response.choices[0].message.content)
"""
ChatCompletion(
    id='chatcmpl-0191f5f9-7736-9092-bf86-3c2d022c72b0',
    choices=[
        Choice(
            finish_reason='tool_calls',
            index=0,
            logprobs=None,
            message=ChatCompletionMessage(
                content='我来为您查询北京的天气情况。\n\n',
                refusal=None,
                role='assistant',
                annotations=None,
                audio=None,
                function_call=None,
                tool_calls=[
                    ChatCompletionMessageFunctionToolCall(
                        id='call_3a58dd87195340c6b7385ae2',
                        function=Function(
                            arguments='{"city": "北京"}',
                            name='get_weather'
                        ),
                        type='function',
                        index=0
                    )
                ]
            )
        )
    ],
    created=1772777517,
    model='deepseek-v3.2',
    object='chat.completion',
    service_tier=None,
    system_fingerprint=None,
    usage=CompletionUsage(
        completion_tokens=50,
        prompt_tokens=355,
        total_tokens=405,
        completion_tokens_details=None,
        prompt_tokens_details=PromptTokensDetails(
            audio_tokens=None,
            cached_tokens=0
        )
    )
)
"""
