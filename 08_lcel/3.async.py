import asyncio

from typing import Any

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from base_client import get_langchain_llm

llm_model = get_langchain_llm("mimo-v2-flash")
prompt_template = ChatPromptTemplate.from_template("请以{topic}为核心，创作一则50字左右、一行成文、留白有哲思的微型故事。")
output_parser = StrOutputParser()
generation_chain = prompt_template | llm_model | output_parser


# 异步函数定义
async def generate_async(topic: str) -> str:
    joke_output = await generation_chain.ainvoke({"topic": topic})
    return joke_output


# 批量异步函数调用
async def batch_generate_async(topics: list) -> tuple[Any]:
    tasks = [generate_async(topic) for topic in topics]
    batch_results = await asyncio.gather(*tasks)
    return batch_results


print("\n\n================== 单话题异步调用 ==================", end="\n")
topics = ["皱巴巴小票"]
result = asyncio.run(batch_generate_async(topics))
print(topics[0] + ": " + result[0])

print("\n\n================== 多话题批量异步调用 ==================", end="\n")
topics = ["呛人的尘", "菜市场余温", "沾满灰的手套"]
batch_results = asyncio.run(batch_generate_async(topics))
for topic, joke in zip(topics, batch_results):
    print(topic + ": " + joke, end="\n\n")
