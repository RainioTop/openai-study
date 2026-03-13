from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableLambda

from base_client import get_langchain_llm


def debug_log(data):
    print(data)
    return data  # 必须原样返回，否则链会中断


model = get_langchain_llm("mimo-v2-flash")

# 构建聊天提示模板：定义生成不同type的提示词模板，包含可替换的{topic}参数
prompt_template = ChatPromptTemplate.from_template(
    "讲一个10个字左右的关于{topic}的{type}吧"  # 提示词模板，{topic}为动态传入的话题参数
)

# 初始化字符串输出解析器：将LLM的原始输出转换为纯字符串（去除多余格式）
output_parser = StrOutputParser()

# 构建调用链: LangChain的Runnable序列：提示模板 → LLM模型 → 输出解析器
# 作用：将用户输入的话题填充到提示模板，传给模型生成结果，最后解析为字符串
generation_chain = (
        prompt_template
        | model
        | RunnableLambda(debug_log)  # 执行日志打印方法
        | output_parser
)

# 执行调用: 调用链式流程，传入话题参数（此处为Java），生成对应笑话
output = generation_chain.invoke({"topic": "Java", "type": "笑话"})

# 打印最终生成的笑话
print(output)
