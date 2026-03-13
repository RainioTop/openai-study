from langchain_core.utils import convert_to_secret_str
from langchain_openai import ChatOpenAI
from langchain_openai.embeddings import OpenAIEmbeddings
from openai import OpenAI

"""
client = OpenAI(
    # API密钥。可以是一个字符串或一个返回字符串的可调用对象。
    # 如果未提供，则从环境变量 OPENAI_API_KEY 中读取。
    api_key="sk-xxxx",

    # 组织ID。如果未提供，则从环境变量 OPENAI_ORG_ID 中读取。
    organization=None,

    # 项目ID。如果未提供，则从环境变量 OPENAI_PROJECT_ID 中读取。
    project=None,

    # Webhook密钥。如果未提供，则从环境变量 OPENAI_WEBHOOK_SECRET 中读取。
    webhook_secret=None,

    # API请求的基础URL。如果未提供，则从环境变量 OPENAI_BASE_URL 中读取，
    # 否则默认为 "https://api.openai.com/v1"。
    base_url="https://api.openai.com/v1",

    # WebSocket连接的基础URL。如果未指定，则使用 base_url 并将协议替换为 'wss://'。
    # 例如：http://example.com 变为 wss://example.com。
    websocket_base_url=None,

    # 超时设置。可以是浮点数（秒）、httpx.Timeout对象或None。
    # 如果未提供（使用 not_given），则使用客户端的默认超时。
    timeout=None,

    # 请求失败时的最大重试次数。默认值为2。
    max_retries=2,

    # 要包含在每个请求中的额外请求头。会与客户端默认请求头合并。
    default_headers=None,

    # 要包含在每个请求中的额外查询参数。
    default_query=None,

    # 自定义的 httpx.Client 实例，用于高级配置。
    http_client=None,

    # 内部参数：启用严格的响应模式验证。可能会在未来移除或更改。
    _strict_response_validation=False,
)
"""

BASE_URL = "https://api.n1n.ai/v1"
API_KEY = "sk-789abcDEF123ghiJKL456mnoPQR789stuVWX012yz987"

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)


def get_langchain_llm(model):
    return ChatOpenAI(
        api_key=convert_to_secret_str(API_KEY),
        base_url=BASE_URL,
        model=model
    )

def get_langchain_embedding(model):
    return OpenAIEmbeddings(
        api_key=convert_to_secret_str(API_KEY),
        base_url=BASE_URL,
        model=model
    )
