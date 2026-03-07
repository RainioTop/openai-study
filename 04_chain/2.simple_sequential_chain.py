from langchain_classic.chains.llm import LLMChain
from langchain_classic.chains.sequential import SimpleSequentialChain
from langchain_core.prompts import PromptTemplate

from base_client import get_langchain_llm

llm = get_langchain_llm("mimo-v2-flash")

# 第一步：定义生成大纲的提示词与链; 使用更具描述性的变量名，明确该模板用于生成"大纲"
outline_prompt_template = PromptTemplate.from_template(
    "请为 {topic} 生成一个简短的文章大纲，仅需 3 个要点。"
)
# 创建大纲生成链
outline_chain = LLMChain(
    llm=llm,
    prompt=outline_prompt_template,
    verbose=True  # 开启详细模式，便于调试查看中间过程
)

# 第二步：定义撰写正文的提示词与链; 明确该模板用于根据大纲撰写"文章"
# 注意：{outline} 将接收上一步链的输出结果
article_prompt_template = PromptTemplate.from_template(
    "请根据以下大纲写一篇 50 字左右的短文：{outline}"
)
# 创建文章撰写链
article_chain = LLMChain(
    llm=llm,
    prompt=article_prompt_template,
    verbose=True
)

# 第三步：组合顺序链并执行; 将两个链串联，形成完整的工作流
# SimpleSequentialChain 会自动将 chain1 的输出作为 chain2 的输入
writing_workflow_chain = SimpleSequentialChain(
    chains=[outline_chain, article_chain],
    verbose=True
)

# 执行工作流，输入主题
final_content = writing_workflow_chain.run(input="人工智能")
print(final_content)