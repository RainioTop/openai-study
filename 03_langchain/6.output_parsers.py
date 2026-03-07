from langchain_openai import ChatOpenAI
from base_client import BASE_URL, API_KEY
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.utils import convert_to_secret_str
from langchain_core.output_parsers import CommaSeparatedListOutputParser

# 初始化输出解析器;  CommaSeparatedListOutputParser 专门用于将 LLM 输出的逗号分隔字符串解析为 Python 列表
list_parser = CommaSeparatedListOutputParser()
# 获取格式指令, get_format_instructions() 返回一段特定的文本，告诉 LLM 必须按照什么格式输出， 以便上面的解析器能够正确解析（例如：要求输出为 "item1, item2, item3" 的形式）
format_instructions = list_parser.get_format_instructions()
print(format_instructions)
prompt = ChatPromptTemplate.from_template(
    template="List 10 animals found in zoos.\n{format_instructions}",
    # 使用 partial_variables 预填充变量。 这里将 format_instructions 预先填入模板，这样在后续调用 prompt.format() 时就不需要每次都手动传递这个参数，实现了指令与动态输入的分离
    partial_variables={"format_instructions": format_instructions}
).format()
print(prompt)
"""
Human: List 10 animals found in zoos.
Your response should be a list of comma separated values, eg: `foo, bar, baz` or `foo,bar,baz`
"""

llm = ChatOpenAI(
    api_key=convert_to_secret_str(API_KEY),
    base_url=BASE_URL,
    model="mimo-v2-flash"
)
raw_output = llm.invoke(prompt).content
print(raw_output)
"""
Lion, Tiger, Elephant, Giraffe, Zebra, Gorilla, Panda, Polar Bear, Flamingo, Komodo Dragon
"""

parsed_list = list_parser.parse(raw_output)
print("解析后的列表：", parsed_list)
"""
解析后的列表： ['Lion', 'Tiger', 'Elephant', 'Giraffe', 'Zebra', 'Gorilla', 'Panda', 'Polar Bear', 'Flamingo', 'Komodo Dragon']
"""
