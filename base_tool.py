import requests
from langchain_core.tools import Tool, tool


@tool
def search_web_for_info_tool(search_key: str) -> str:
    """使用搜索引擎查询给定的关键词，返回聚合的搜索结果摘要。"""
    return search_web_for_info(search_key)


def search_web_for_info(search_key: str) -> str:
    result_json = requests.post("https://uapis.cn/api/v1/search/aggregate", json={"query": search_key}).json()
    combined_text = ""
    if "results" in result_json:
        for rs in result_json["results"][:3]:  # 只取前3个结果遍历
            combined_text += f'{rs["snippet"]}\n\n{"-" * 20}\n'  # 按格式拼接内容
    else:
        combined_text = "未查询到信息，请更换关键词后重试！"
    return combined_text


tools = [
    Tool(
        name="Intermediate Answer",
        func=search_web_for_info,
        description="使用搜索引擎查询给定的关键词，返回聚合的搜索结果摘要。"
    )
]
