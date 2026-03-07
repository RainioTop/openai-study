from langchain_classic.chains.llm import LLMChain
from langchain_classic.chains.router import MultiPromptChain
from langchain_core.prompts import PromptTemplate

from base_client import get_langchain_llm

llm = get_langchain_llm("mimo-v2-flash")

# 配置专门领域的提示词信息; 注意：'description' 字段至关重要，路由 LLM 会根据它来判断用户输入属于哪个类别
prompt_infos = [
    {
        "name": "physics",
        "description": "适合回答关于物理学、力、能量、运动的问题。",
        "prompt_template": "你是一位聪明的物理学家。请首先介绍一下自己后回答以下物理问题：\n{input}"
    },
    {
        "name": "math",
        "description": "适合回答关于数学计算、代数、几何的问题。",
        "prompt_template": "你是一位聪明的数学学家。请首先介绍一下自己后回答以下数学问题：\n{input}"
    }
]

# 配置默认链 (Fallback Chain); 当输入不匹配任何专门领域时，使用此通用模板
default_template = PromptTemplate.from_template("你是一个通用助手。请首先介绍一下自己后回答：{input}")
default_chain = LLMChain(
    llm=llm,
    prompt=default_template
)

# 构建路由链; MultiPromptChain 会自动根据输入内容选择上述配置中的一个，或回退到 default_chain
chain = MultiPromptChain.from_prompts(
    llm=llm,
    prompt_infos=prompt_infos,
    default_chain=default_chain,
    verbose=True
)

# 定义测试用例：(问题内容，测试目的说明)
test_cases = [
    ("牛顿第二定律是什么？", "测试物理问题路由"),
    ("123 乘以 456 等于多少？", "测试数学问题路由"),
    ("你今天心情怎么样？", "测试闲聊 (默认链路由)"),
]

for question, purpose in test_cases:
    print(f"\n--- {purpose} ---")
    print(f"输入：{question}")

    # 执行链调用
    result = chain.run(question)

    print(f"输出：{result}")
    print("-" * 30)
