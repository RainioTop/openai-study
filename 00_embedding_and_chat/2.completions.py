from base_client import client

"""
client.completions.create(
    # 必需：要使用的模型 ID。
    # 支持的模型包括 "gpt-3.5-turbo-instruct"、"davinci-002"、"babbage-002"，也可传入其他兼容的自定义模型名。
    # 可通过 List models API 查看所有可用模型，或参考 OpenAI 官方的模型概述文档。
    model="mimo-v2-flash",

    # 必需：用于生成补全文本的提示词。
    # 格式支持：单个字符串、字符串列表、整数列表（token ID）、整数列表的列表。
    # 注意：<|endoftext|> 是模型训练时的文档分隔符，如果未指定提示词，模型会从新文档开头开始生成。
    prompt="What are Dogs?",

    # 可选：在服务器端生成指定数量的补全候选，返回其中"最优"（每 token 对数概率最高）的结果。
    # 该参数不能与流式输出（stream=True）一起使用。
    # 当与 n 参数一起使用时，best_of 必须大于 n（best_of 控制候选数，n 控制返回数）。
    # 注意：该参数会生成多个补全结果，可能快速消耗 token 配额，需谨慎设置 max_tokens 和 stop 参数。
    best_of=None,

    # 可选：是否在补全结果中回显输入的提示词。
    # 布尔值，默认 False。设置为 True 时，返回结果会包含原始提示词 + 生成的补全文本。
    echo=None,

    # 可选：频率惩罚系数，取值范围 [-2.0, 2.0]。
    # 正值会根据新 token 在文本中已出现的频率进行惩罚，降低模型重复生成相同内容的概率。
    # 负值会鼓励模型重复生成已出现的内容。
    frequency_penalty=None,

    # 可选：调整指定 token 出现在补全结果中的概率。
    # 接受一个字典，键为 token ID（字符串格式），值为 [-100, 100] 之间的整数。
    # 数学上，该值会被加到模型生成的 logits 上，-100 表示禁止该 token，100 表示强制选择该 token。
    # 示例：{"50256": -100} 可阻止 <|endoftext|> token 被生成。
    logit_bias=None,

    # 可选：返回指定数量的最可能输出 token 的对数概率。
    # 取值范围 0-5（最大值为 5），设置为 N 时，API 会返回 N 个最可能的 token 及其对数概率。
    # 结果中始终会包含采样到的 token 的对数概率，因此返回的元素数量最多为 logprobs + 1。
    logprobs=None,

    # 可选：生成补全文本的最大 token 数。
    # 提示词的 token 数 + max_tokens 不能超过模型的上下文长度限制。
    # 可使用 tiktoken 库计算 token 数量，避免超出限制。
    max_tokens=None,

    # 可选：为每个提示词生成的补全结果数量。
    # 注意：该参数会生成多个补全结果，可能快速消耗 token 配额，需合理设置 max_tokens 和 stop 参数。
    n=None,

    # 可选：存在惩罚系数，取值范围 [-2.0, 2.0]。
    # 正值会根据新 token 是否已出现在文本中进行惩罚，提高模型讨论新主题的概率。
    # 负值会鼓励模型继续讨论已提及的主题。
    presence_penalty=None,

    # 可选：随机种子，用于让生成结果尽可能具有确定性。
    # 设置相同的 seed 和其他参数，重复请求应返回相同结果（不保证 100% 确定）。
    # 可通过 system_fingerprint 响应参数监控后端变化。
    seed=None,

    # 可选：停止序列，模型生成到该序列时会停止，返回结果不包含该序列。
    # 支持单个字符串、字符串列表，最多可设置 4 个停止序列。
    # 注意：最新的 o3 和 o4-mini 推理模型不支持该参数。
    stop=None,

    # 可选：是否以流式方式返回部分生成结果。
    # 设置为 True 时，token 会以 Server-Sent Events (SSE) 形式实时返回，最后以 "data: [DONE]" 结束。
    # 流式返回时无法使用 best_of 参数。
    stream=None,

    # 可选：流式响应的配置选项，仅在 stream=True 时生效。
    # 可配置如 include_usage（是否返回 token 使用量）等参数。
    stream_options=None,

    # 可选：插入到补全文本后的后缀。
    # 仅 gpt-3.5-turbo-instruct 模型支持该参数。
    suffix=None,

    # 可选：采样温度，取值范围 [0, 2]。
    # 较高值（如 0.8）使输出更随机，较低值（如 0.2）使输出更确定、聚焦。
    # 建议仅调整 temperature 或 top_p 中的一个，不要同时调整。
    temperature=None,

    # 可选：核采样参数，取值范围 (0, 1]。
    # 模型仅考虑累计概率质量达到 top_p 的 token，例如 0.1 表示仅考虑前 10% 概率的 token。
    # 是 temperature 的替代方案，建议仅调整其中一个。
    top_p=None,

    # 可选：代表终端用户的唯一标识符。
    # 用于帮助 OpenAI 监控和检测滥用行为，提升安全性。
    user=None,

    # 以下参数用于高级请求定制，一般不需要手动设置：

    # 可选：发送额外的 HTTP 请求头。
    # 传入字典格式，优先级高于客户端默认配置和方法参数。
    extra_headers=None,

    # 可选：添加额外的 URL 查询参数。
    # 传入字典格式，优先级高于客户端默认配置和方法参数。
    extra_query=None,

    # 可选：添加额外的 JSON 请求体属性。
    # 传入字典格式，优先级高于客户端默认配置和方法参数。
    extra_body=None,

    # 可选：覆盖客户端级别的默认超时设置（单位：秒）。
    # 可传入浮点数、httpx.Timeout 对象或 None。
    timeout=None,
)
"""

# 简单的文本补全任务
response = client.completions.create(
    model="mimo-v2-flash",
    prompt="What are Dogs?"
)

print(response.choices[0].text)

"""
# Completion 响应对象：包含模型生成的补全结果及相关元数据
completion_response = Completion(
    # 本次补全请求的唯一标识符，用于追踪和排查问题
    id='4b52e251d50e4a7093f260662b5724d3',
    
    # 补全结果列表，每个元素对应一个生成的补全选项（数量由请求时的 n 参数控制）
    choices=[
        CompletionChoice(
            # 生成停止的原因：
            # - stop：达到停止序列或自然结束
            # - length：达到 max_tokens 限制
            # - content_filter：内容审核过滤
            # - null：流式输出未完成
            finish_reason='stop',
            
            # 该补全选项在列表中的索引位置（从 0 开始）
            index=0,
            
            # 生成 token 的对数概率信息，仅在请求时指定 logprobs 参数才会返回
            logprobs=None,
            
            # 模型生成的补全文本内容
            text=' Dogs are domesticated mammals, not natural wild animals. They have been selectively bred for thousands of years for various purposes, including companionship, hunting, herding, and guarding. Dogs belong to the family Canidae and the genus *Canis*. The most common species is *Canis lupus familiaris*, which is the domestic dog.  \n\nWould you like to know more about their behavior, history, breeds, or care?',
            
            # 消息对象，通常为空（该字段更多用于 Chat Completion 接口）
            message={},
            
            # 引用/参考信息，若模型生成内容参考了外部数据则会返回，此处无参考数据
            refs=None,
            
            # 服务等级，标识请求使用的服务层级（如基础版/高级版），此处未使用
            service_tier=None
        )
    ],
    
    # 响应创建的时间戳（Unix 时间，单位：秒），对应 1772698364 转换为北京时间可查看具体时间
    created=1772698364,
    
    # 本次请求使用的模型名称
    model='mimo-v2-flash',
    
    # OpenAI API 响应对象类型标识，text_completion 表示文本补全类型
    object='text_completion',
    
    # 系统指纹，用于标识模型后端的版本/配置，设置 seed 参数时可通过该字段验证确定性
    system_fingerprint=None,
    
    # Token 使用量统计信息，用于计费和成本核算
    usage=CompletionUsage(
        # 生成补全文本消耗的 token 数量
        completion_tokens=89,
        
        # 输入提示词消耗的 token 数量
        prompt_tokens=4,
        
        # 本次请求总共消耗的 token 数量（prompt_tokens + completion_tokens）
        total_tokens=93,
        
        # 补全 token 的详细拆分（如推理 token、普通 token 等），此处无详细数据
        completion_tokens_details=None,
        
        # 提示词 token 的详细拆分
        prompt_tokens_details=PromptTokensDetails(
            # 音频相关 token 数量（文本补全接口无此数据）
            audio_tokens=None,
            # 缓存命中的 token 数量（命中缓存可减少计费）
            cached_tokens=0
        ),
        
        # 推理相关 token 数量（部分模型/接口会统计，此处无推理消耗）
        reasoning_tokens=0,
        
        # 输入 token 详细信息（与 prompt_tokens_details 语义一致，兼容不同版本字段）
        input_tokens_details={'cached_tokens': 0},
        
        # 输出 token 数量（等同于 completion_tokens，兼容字段）
        output_tokens=89,
        
        # 输入 token 数量（等同于 prompt_tokens，兼容字段）
        input_tokens=4
    )
)
"""
