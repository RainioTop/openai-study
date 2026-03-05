from base_client import client

"""
client.embeddings.create(
    # 必需：要嵌入的输入文本。
    # 可以是字符串、字符串列表、整数列表（token IDs）或整数列表的列表。
    # 单次请求可包含多个输入，但所有输入的总 token 数不能超过 300,000。
    # 每个输入不能超过模型的最大 token 限制（如 8192），且不能为空字符串。
    input="This is a Dog.",

    # 必需：使用的模型 ID，例如 "text-embedding-ada-002" 或 "text-embedding-3-small"。
    # 可以是字符串或 EmbeddingModel 枚举值。
    model="text-embedding-ada-002",

    # 可选：输出嵌入向量的维度数。仅 text-embedding-3 及之后模型支持。
    # 如果不指定，则使用模型的默认维度。
    dimensions=None,

    # 可选：返回嵌入的格式。可以是 "float"（浮点数列表）或 "base64"（base64 编码的字节）。
    # 如果未提供，默认使用 "base64"，但库会自动将 base64 解码为浮点数列表。
    encoding_format=None,  # 实际默认值由库内部处理，可显式指定 "float" 或 "base64"

    # 可选：代表最终用户的唯一标识符，用于帮助 OpenAI 监控和检测滥用。
    user=None,

    # 以下参数用于高级请求定制，一般不需要设置：

    # 可选：发送额外的 HTTP 请求头。
    extra_headers=None,

    # 可选：添加额外的 URL 查询参数。
    extra_query=None,

    # 可选：添加额外的 JSON 属性到请求体中。
    extra_body=None,

    # 可选：覆盖客户端级别的超时设置（秒）。
    timeout=None,
)
"""

response = client.embeddings.create(
    input="This is a Dog.",
    model="text-embedding-ada-002"
)
print(response.data[0].embedding)
