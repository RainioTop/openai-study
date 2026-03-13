from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from base_client import get_langchain_llm

model = get_langchain_llm("mimo-v2-flash")

prompt_template = ChatPromptTemplate.from_template(
    "讲一个50个字左右的关于{topic}的{type}吧"
)

output_parser = StrOutputParser()
generation_chain = (
        prompt_template
        | model
        | output_parser
)

print("\n\n================== 流式生成结果 ==================", end="\n", flush=True)
stream_iterator = generation_chain.stream({"topic": "星际", "type": "科幻短篇"})
for chunk in stream_iterator:
    print(chunk, end="", flush=True)

batch_inputs = [
    {"topic": "考试", "type": "冷笑话"},
    {"topic": "旧屋", "type": "温情故事"},
    {"topic": "外卖", "type": "脑洞故事"}
]
batch_results = generation_chain.batch(
    inputs=batch_inputs,
    max_concurrency=2  # 限制并发
)
print("\n\n================== 批量生成结果 ==================")
for i, result in enumerate(batch_results):
    print(f"{i + 1}. " + result, end="\n\n")
