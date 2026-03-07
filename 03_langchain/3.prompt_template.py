from langchain_core.messages import HumanMessage

from langchain_openai import ChatOpenAI
from base_client import BASE_URL, API_KEY
from langchain_core.prompts import PromptTemplate
from langchain_core.utils import convert_to_secret_str

# 方式一：显式定义输入变量 (Explicit Definition); 适用于需要明确指定输入参数，或模板逻辑较复杂的场景
prompt_template_manual = PromptTemplate(
    input_variables=["animal", "body_part"],  # 显式声明模板需要的变量
    template="What shape is a {animal}'s {body_part}?"  # 提示词模板字符串
)
# 填入具体变量值，生成最终的提示词字符串
rendered_prompt_v1 = prompt_template_manual.format(animal="pig", body_part="ear")
print(f"方式一结果：{rendered_prompt_v1}")
"""
What shape is a pig's ear?
"""

# 方式二：使用快捷方法自动推断 (Auto Inference); 适用于简单模板，from_template 会自动从字符串中提取 { } 内的变量名
prompt_template_auto = PromptTemplate.from_template("What shape is a {animal}'s {body_part}?")
rendered_prompt_v2 = prompt_template_auto.format(animal="pig", body_part="ear")
print(f"方式二结果：{rendered_prompt_v2}")

# 方式三：使用 Jinja2 模板格式 (Jinja2 Template); 适用于需要复杂逻辑的模板（如条件判断、循环、过滤器等）
# 注意：Jinja2 使用双大括号 {{ }} 包裹变量，需指定 template_format="jinja2
prompt_template_jinja2 = PromptTemplate.from_template("What shape is a {{animal}}'s {{body_part}}?", template_format="jinja2")
rendered_prompt_v3 = prompt_template_auto.format(animal="pig", body_part="ear")
print(f"方式三结果：{rendered_prompt_v3}")

llm = ChatOpenAI(
    api_key=convert_to_secret_str(API_KEY),
    base_url=BASE_URL,
    model="mimo-v2-flash"
)

# 测试 Prompt 模板生成 Prompt
result = llm.invoke([HumanMessage(rendered_prompt_v3)])
print(result.content)
