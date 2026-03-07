from langchain_classic.chains.llm import LLMChain
from langchain_classic.chains.sequential import SequentialChain
from langchain_core.output_parsers import CommaSeparatedListOutputParser
from langchain_core.prompts import PromptTemplate

from base_client import get_langchain_llm

llm = get_langchain_llm("mimo-v2-flash")

# 第一步：配置关键词生成环节; 获取逗号分隔列表的格式指令 (例如："Your response should be a list of comma separated values...")
# 注意：这里主要利用 parser 生成提示词指令，而非直接解析输出结果
keyword_format_instructions = CommaSeparatedListOutputParser().get_format_instructions()

# 定义生成关键词的提示词模板,使用 partial_variables 将格式指令预注入模板，避免每次调用都传递该参数
keyword_gen_prompt = PromptTemplate.from_template(
    template="请根据 {topic} 主题生成 {n} 个关键词。\n{parser}",
    partial_variables={"parser": keyword_format_instructions}
)

# 创建关键词生成链，output_key 指定了该链的输出变量名，供后续链使用
keyword_gen_chain = LLMChain(
    llm=llm,
    prompt=keyword_gen_prompt,
    output_key="topic_keys",  # 输出变量名，必须与下一步的输入变量名一致
    verbose=True
)

# 第二步：配置关键词描述环节; 定义描述关键词的提示词模板
# 输入变量 {topic_keys} 将自动接收上一步链的输出
keyword_desc_prompt = PromptTemplate.from_template(
    "请从 {topic_keys} 中任意选择一个关键词进行 50 字左右的描述。"
)
keyword_desc_chain = LLMChain(
    llm=llm,
    prompt=keyword_desc_prompt,
    output_key="final_description",  # 最终输出变量名
    verbose=True
)

# 第三步：组合顺序链并执行; 使用 SequentialChain 而非 SimpleSequentialChain
# 原因：整个工作流的初始输入包含多个变量 (topic, n)，而 SimpleSequentialChain 仅支持单输入
workflow_chain = SequentialChain(
    chains=[keyword_gen_chain, keyword_desc_chain],
    input_variables=["topic", "n"],       # 工作流的外部输入变量
    output_variables=["final_description"], # 工作流的最终输出变量
    verbose=True
)

# 执行工作流
result = workflow_chain.run(topic="人工智能", n=5)
print(result)