import requests
from langchain_classic.chains.llm import LLMChain
from langchain_classic.chains.sequential import SequentialChain
from langchain_classic.chains.transform import TransformChain
from langchain_core.prompts import PromptTemplate

from base_client import get_langchain_llm


# 数据获取函数：调用天气 API 获取原始信息
def fetch_weather_data(inputs):
    return {"information": requests.get("https://uapis.cn/api/v1/misc/weather").text}


llm = get_langchain_llm("mimo-v2-flash")

# 构建 TransformChain：负责数据预处理（调用 API）
weather_fetch_chain = TransformChain(
    transform=fetch_weather_data,  # 同步转换函数
    atransform=None,
    input_variables=[],
    output_variables=["information"],
    verbose=True
)

weather_answer_prompt = PromptTemplate.from_template("""
这是你的已知信息: {information}

请严格按照以下要求回答问题：
1. 仅基于上述已知信息回答，不编造内容；
2. 直接给出问题的答案，不要添加「根据您提供的信息」「根据已知信息」等多余开头/客套话；
3. 答案简洁，无需额外解释。

问题：{user_input}
""")

# 构建 TransformChain：负责数据预处理（调用 API）
weather_answer_chain = LLMChain(
    llm=llm,
    prompt=weather_answer_prompt,
    output_key="final_answer",
    verbose=True
)

# 构建 SequentialChain：串联多个子链，形成完整工作流
weather_qa_chain = SequentialChain(
    chains=[weather_fetch_chain, weather_answer_chain],
    input_variables=["user_input"],
    output_variables=["final_answer"],
    verbose=True
)

result = weather_qa_chain.invoke({"user_input": "今天适合晾晒衣服吗？"})
print(result['final_answer'])
