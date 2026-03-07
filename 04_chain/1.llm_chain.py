from langchain_classic.chains.llm import LLMChain
from langchain_core.prompts import ChatPromptTemplate
from base_client import get_langchain_llm

llm = get_langchain_llm("mimo-v2-flash")

prompt_template = ChatPromptTemplate.from_messages([
    ("user", "请用简洁的语言介绍{topic}, 控制在20个字以内。")
])

# LLMChain 是 LangChain 框架中最基础、最核心的链（Chain）类型
llm_chain = LLMChain(
    llm=llm,
    prompt=prompt_template,
    verbose=True
)

# 方式 1：run() - 最简单，直接传参; 适用场景：快速测试，单个输入
response_single_run = llm_chain.run(topic="人工智能")
print(f"[Run 方式] 响应内容：{response_single_run}")

# 方式 2：predict() - 更规范，显式指定参数; 适用场景：需要明确参数映射，旧版推荐写法
response_single_predict = llm_chain.predict(topic="大语言模型")
print(f"[Predict 方式] 响应内容：{response_single_predict}")

# 方式 3：apply() - 批量执行; 适用场景：需要并行处理多个输入列表
batch_prompt_data = [
    {"topic": "LangChain"},
    {"topic": "Python"}
]
responses_batch = llm_chain.apply(batch_prompt_data)
print(f"[Apply 批量方式] 响应数量：{len(responses_batch)}")
