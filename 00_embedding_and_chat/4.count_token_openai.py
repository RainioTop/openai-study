import tiktoken

# 方法一：通过模型名称获取编码器（推荐）
encoding = tiktoken.encoding_for_model("gpt-5")

# 方法二：直接指定编码名称
# encoding = tiktoken.get_encoding("cl100k_base")

content = "What is a dog? Please answer in one sentence."
# 将文本编码为 token ID 列表
tokens = encoding.encode(content)

# 统计 token 数量
content_tokens = len(tokens)
print(f"Token 数：{content_tokens}")

# 可选：查看具体的 token ID
print(f"Token IDs: {tokens}")

# 可选：将 token ID 解码回文本
decoded_text = encoding.decode(tokens)
print(f"解码文本：{decoded_text}")

"""
# 下面这种Prompt默认占用6个Token, prompt_token = user_content_token + 6
messages=[
        {"role": "user", "content": ""}
]

# 下面这种Prompt默认占用10个Token, prompt_token = system_content_token + user_content_token + 10
messages=[
    {"role": "system", "content": ""},
    {"role": "user", "content": ""}
]

# GPT-5返回时, 默认占位占10Token, response_token = response_content_token + 10

# Token总消耗 = prompt_token + response_token
"""
