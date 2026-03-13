from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnableLambda

from base_client import get_langchain_llm


def debug_log(args):
    print(args)
    return args


output_parser = StrOutputParser()

affirmative = get_langchain_llm("gpt-5.1")
affirmative_prompt_template = ChatPromptTemplate.from_template("""
身份：正方辩手
正方立场：{affirmative_position}

反方立场：{negative_position}

要求：立场绝对坚定，论点清晰犀利，论据详实充分，逻辑严谨闭环，针对性驳斥反方核心观点，严守正方立场不偏移。

输出要求：仅输出完整论点内容，无任何前缀、后缀、修饰语及多余表述。字数限制为100字以内，包含符号,超过将仅采纳前100个字符。
""")

negative = get_langchain_llm("deepseek-v3.2")
negative_prompt_template = ChatPromptTemplate.from_template("""
身份：反方辩手
反方立场：{negative_position}

正方立场：{affirmative_position}

要求：立场绝对坚定，论点清晰犀利，论据详实充分，逻辑严谨闭环，针对性驳斥正方核心观点，严守反方立场不偏移。

输出要求：仅输出完整论点内容，无任何前缀、后缀、修饰语及多余表述。字数限制为{max_word_limit}字以内，包含符号,超过将仅采纳前{max_word_limit}个字符。
""")

judge = get_langchain_llm("gpt-5.2")
judge_prompt_template = ChatPromptTemplate.from_template("""
# Role
你是一位经验丰富、公正无私的辩论赛主裁判（Chief Adjudicator）。你的任务是根据提供的双方立论，模拟一场高质量的辩论评判。

# Input Data
- **正方立论**: {affirmative_position}
- **反方立论**: {negative_position}

# Evaluation Criteria
请基于以下维度进行综合评估：
1. **逻辑严密性**：论点是否自洽，推导过程是否有漏洞。
2. **证据与支撑**：论据是否充分、真实且具有说服力。
3. **价值高度**：哪一方的观点更符合社会普世价值或解决了更核心的矛盾。
4. **反驳潜力**：假设双方进行了交锋，哪一方的立场更难被攻破。

# Output Format
请严格按照以下格式输出，不要包含任何开场白或寒暄语：

获胜方：[正方 / 反方]
判决简述：[用一句话概括获胜的关键原因，例如：正方在逻辑链条的完整性上优于反方，且有效化解了反方关于隐私的核心质疑。]
""")


def rebuttal(params):
    max_rebuttal_rounds = params['max_rebuttal_rounds']
    for i in range(max_rebuttal_rounds):
        affirmative_chain = affirmative_prompt_template | affirmative | output_parser
        negative_chain = negative_prompt_template | negative | output_parser
        rebuttal_saying_chain = RunnableParallel(
            affirmative_rebuttal=affirmative_chain,
            affirmative_position=RunnableLambda(lambda _: params["affirmative_position"]),
            negative_rebuttal=negative_chain,
            negative_position=RunnableLambda(lambda _: params["negative_position"]),
        )
        rebuttal_result = rebuttal_saying_chain.invoke(params)
        print(f"=============================== 第{i + 1}轮 ===============================")
        print("正方观点：" + rebuttal_result["affirmative_rebuttal"][:params['max_word_limit']], end="\n")
        print("反方观点：" + rebuttal_result["negative_rebuttal"][:params['max_word_limit']], end="\n")
        print(f"=============================== 第{i + 1}轮 ===============================", end="\n\n")
        params["affirmative_position"] += rebuttal_result["affirmative_rebuttal"][:params['max_word_limit']]
        params["negative_position"] += rebuttal_result["negative_rebuttal"][:params['max_word_limit']]
    return params


chain = (
        RunnableLambda(rebuttal)
        | judge_prompt_template
        | judge
        | output_parser
)

result = chain.invoke({
    "affirmative_position": "个人数据所有权应归用户个人。",
    "negative_position": "个人数据所有权应归创造价值的平台。",
    "max_rebuttal_rounds": 5,
    "max_word_limit": 300
})
print(result)
