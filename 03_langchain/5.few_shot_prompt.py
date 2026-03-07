from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.utils import convert_to_secret_str
from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate
from langchain_core.example_selectors import SemanticSimilarityExampleSelector

from base_client import BASE_URL, API_KEY

# 定义示例
examples = [
    # --- 正面情感 (Positive) ---
    {"input": "这部电影太精彩了", "output": "正面"},
    {"input": "体验超出预期，非常喜欢！", "output": "正面"},
    {"input": "物流很快，包装完好，五星好评", "output": "正面"},
    {"input": "这个价格能买到这样的质量，真的值了", "output": "正面"},
    {"input": "客服很耐心，问题都解决了", "output": "正面"},
    {"input": "朋友推荐来的，果然没有失望", "output": "正面"},

    # --- 负面情感 (Negative) ---
    {"input": "服务太差劲了", "output": "负面"},
    {"input": "用了两天就出故障，太坑了", "output": "负面"},
    {"input": "发货慢得要死，等了一周还没到", "output": "负面"},
    {"input": "颜色和图片完全不一样，差评", "output": "负面"},
    {"input": "再也不买了，浪费钱", "output": "负面"},
    {"input": "客服态度恶劣，解决问题慢", "output": "负面"},

    # --- 中性情感 (Neutral) ---
    {"input": "还可以吧", "output": "中性"},
    {"input": "没什么亮点，也没什么大毛病", "output": "中性"},
    {"input": "凑合能用吧，毕竟便宜", "output": "中性"},
    {"input": "目前看来还行，后续再追评", "output": "中性"},
    {"input": "价格有点贵，但功能还可以", "output": "中性"},
    {"input": "习惯性好评，东西中规中矩", "output": "中性"},
]

# 定义示例模板（描述单个示例的格式）
example_prompt = PromptTemplate(
    input_variables=["input", "output"],
    template="输入: {input}\n输出: {output}"
)

# 方案一： 不使用示例选择器， 创建少样本提示模板（不使用选择器，会包含所有示例）
few_shot_prompt_without_selector = FewShotPromptTemplate(
    examples=examples,  # 传入所有示例数据
    example_prompt=example_prompt,  # 单个示例的格式化模板
    prefix="请根据以下示例进行情感分析：",  # 提示词前缀（示例的说明文字）
    suffix="输入: {input}\n输出:",  # 提示词后缀（待预测的输入占位符）
    input_variables=["input"]  # 需要传入的变量名
)
# 生成最终的提示词
final_prompt_without_selector = few_shot_prompt_without_selector.format(input="产品质量很不错")
print(final_prompt_without_selector)

# 分隔符
print("".join(["=" for _ in range(100)]))

# 方案二：使用语义相似度示例选择器, 创建语义相似度示例选择器（根据输入文本选择最相似的示例）
semantic_example_selector = SemanticSimilarityExampleSelector.from_examples(
    examples=examples,  # 原始示例数据集
    # 配置OpenAI嵌入模型（用于计算文本的语义向量）
    embeddings=OpenAIEmbeddings(
        api_key=convert_to_secret_str(API_KEY),  # API密钥（安全格式）
        base_url=BASE_URL,  # API访问地址
        model="text-embedding-3-small"  # 轻量级嵌入模型，兼顾效果和速度
    ),
    vectorstore_cls=Chroma,  # 用于存储向量的数据库类型（轻量级本地向量库）
    input_keys=["input"],  # 用于计算相似度的字段名（对应示例中的input字段）
    k=3,  # 选择最相似的3个示例（可根据需求调整）
)

# 创建少样本提示模板（使用选择器，仅包含最相似的示例）
few_shot_prompt_with_selector = FewShotPromptTemplate(
    example_selector=semantic_example_selector,  # 传入示例选择器（替代直接传入examples）
    example_prompt=example_prompt,  # 单个示例的格式化模板
    prefix="请根据以下示例进行情感分析：",  # 提示词前缀
    suffix="输入: {input}\n输出:",  # 提示词后缀
    input_variables=["input"]  # 需要传入的变量名
)
final_prompt_with_selector = few_shot_prompt_with_selector.format(input="产品质量很不错")
print(final_prompt_with_selector)
