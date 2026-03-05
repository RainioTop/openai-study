from base_client import client

"""
client.chat.completions.create(
    # 必需：对话消息列表，构成当前的对话上下文。
    # 根据使用的模型不同，支持文本、图片、音频等不同模态的消息类型。
    # 每条消息需包含 role（角色：system/user/assistant/function/tool 等）和 content（内容）字段。
    # 示例：[{"role": "user", "content": "你好，请介绍一下人工智能"}]
    messages=[{"role": "user", "content": "What are Dogs?"}],

    # 必需：用于生成响应的模型 ID。
    # 支持的模型包括 "gpt-4o"、"gpt-3.5-turbo"、"o3"、"o4-mini" 等，也可传入自定义兼容模型名。
    # 可通过 List models API 查看所有可用模型，或参考 OpenAI 官方模型概述文档。
    model="gpt-4o-2024-08-06",

    # 可选：音频输出参数，仅在 modalities=["audio"] 时必填。
    # 用于配置音频输出的格式、语音、速度等参数，仅 gpt-4o-audio-preview 模型支持。
    # 参考 OpenAI 音频指南了解具体配置项。
    audio=None,

    # 可选：频率惩罚系数，取值范围 [-2.0, 2.0]。
    # 正值会根据新 token 在文本中已出现的频率进行惩罚，降低模型重复生成相同内容的概率。
    # 负值会鼓励模型重复生成已出现的内容。
    frequency_penalty=None,

    # 可选：已废弃，建议使用 tool_choice 替代。
    # 控制模型是否调用函数，可选值：none/auto 或 {"name": "函数名"}。
    # none：不调用函数，仅生成消息；auto：模型自主选择；指定函数名：强制调用该函数。
    function_call=None,

    # 可选：已废弃，建议使用 tools 替代。
    # 模型可调用的函数列表，需包含函数名、描述、参数schema等信息。
    functions=None,

    # 可选：调整指定 token 出现在响应中的概率。
    # 接受一个字典，键为 token ID（字符串格式），值为 [-100, 100] 之间的整数。
    # 数学上，该值会被加到模型生成的 logits 上，-100 表示禁止该 token，100 表示强制选择该 token。
    logit_bias=None,

    # 可选：是否返回输出 token 的对数概率。
    # 布尔值，设置为 True 时，会返回 message.content 中每个输出 token 的对数概率。
    logprobs=None,

    # 可选：生成补全内容的最大 token 上限（包含推理 token 和可见输出 token）。
    # 替代了旧的 max_tokens 参数，o 系列推理模型仅支持该参数。
    max_completion_tokens=None,

    # 可选：已废弃，建议使用 max_completion_tokens 替代。
    # 生成聊天补全的最大 token 数，不兼容 o 系列推理模型。
    max_tokens=None,

    # 可选：附加到对象的键值对元数据，最多 16 组。
    # 键的最大长度 64 字符，值的最大长度 512 字符，可用于结构化存储额外信息或筛选查询。
    metadata=None,

    # 可选：期望模型生成的输出模态类型列表。
    # 默认值 ["text"]，gpt-4o-audio-preview 模型支持 ["text", "audio"]（同时生成文本和音频）。
    modalities=None,

    # 可选：为每个输入消息生成的补全结果数量。
    # 注意：该参数会生成多个补全结果，可能快速消耗 token 配额，建议保持 n=1 以控制成本。
    n=None,

    # 可选：是否启用并行工具调用。
    # 布尔值，开启后模型可同时调用多个工具，而非串行调用。
    parallel_tool_calls=None,

    # 可选：静态预测输出内容，例如正在重新生成的文本文件内容。
    prediction=None,

    # 可选：存在惩罚系数，取值范围 [-2.0, 2.0]。
    # 正值会根据新 token 是否已出现在文本中进行惩罚，提高模型讨论新主题的概率。
    # 负值会鼓励模型继续讨论已提及的主题。
    presence_penalty=None,

    # 可选：提示缓存键，用于优化缓存命中率，替代了 user 字段。
    # OpenAI 会根据该键缓存相似请求的响应，提升请求速度并降低成本。
    prompt_cache_key=None,

    # 可选：提示缓存保留策略。
    # 可选值："in-memory"（内存缓存）、"24h"（24小时扩展缓存），扩展缓存可延长缓存有效期至24小时。
    prompt_cache_retention=None,

    # 可选：推理模型的推理努力程度约束。
    # 支持值：none/minimal/low/medium/high/xhigh，不同模型支持的取值不同。
    # 降低推理努力程度可提升响应速度，减少推理 token 消耗。
    reasoning_effort=None,

    # 可选：响应格式配置，控制模型输出的格式。
    # 1. {"type": "json_schema", "json_schema": {...}}：结构化输出，强制匹配指定 JSON Schema；
    # 2. {"type": "json_object"}：旧版 JSON 模式，确保输出为合法 JSON；
    # 建议优先使用 json_schema 模式（支持的模型）。
    response_format=None,

    # 可选：安全标识符，用于检测违反使用政策的用户。
    # 应为唯一标识用户的字符串（最大 64 字符），建议哈希用户的用户名/邮箱以保护隐私。
    safety_identifier=None,

    # 可选：随机种子，用于让生成结果尽可能具有确定性。
    # 设置相同的 seed 和其他参数，重复请求应返回相同结果（不保证 100% 确定）。
    # 可通过 system_fingerprint 响应参数监控后端变化。
    seed=None,

    # 可选：请求的服务层级，控制处理类型和性能/价格。
    # 可选值：auto/default/flex/scale/priority；auto 表示使用项目配置的默认层级。
    # 响应中会返回实际使用的服务层级（可能与请求值不同）。
    service_tier=None,

    # 可选：停止序列，模型生成到该序列时会停止，返回结果不包含该序列。
    # 支持单个字符串、字符串列表，最多可设置 4 个停止序列。
    # 注意：最新的 o3 和 o4-mini 推理模型不支持该参数。
    stop=None,

    # 可选：是否存储本次聊天补全请求的输出。
    # 布尔值，设置为 True 时，输出会被存储用于模型蒸馏/评估，仅支持文本和 8MB 以内的图片输入。
    store=None,

    # 可选：是否以流式方式返回部分生成结果。
    # 设置为 True 时，token 会以 Server-Sent Events (SSE) 形式实时返回，最后以 "data: [DONE]" 结束。
    stream=None,

    # 可选：流式响应的配置选项，仅在 stream=True 时生效。
    # 可配置如 include_usage（是否返回 token 使用量）等参数。
    stream_options=None,

    # 可选：采样温度，取值范围 [0, 2]。
    # 较高值（如 0.8）使输出更随机，较低值（如 0.2）使输出更确定、聚焦。
    # 建议仅调整 temperature 或 top_p 中的一个，不要同时调整。
    temperature=None,

    # 可选：工具调用选择策略，控制模型是否/调用哪个工具。
    # 可选值：
    # 1. none：不调用任何工具，仅生成消息；
    # 2. auto：模型自主选择生成消息或调用工具；
    # 3. required：必须调用至少一个工具；
    # 4. {"type": "function", "function": {"name": "工具名"}}：强制调用指定工具。
    tool_choice=None,

    # 可选：模型可调用的工具列表，支持自定义工具和函数工具。
    # 每个工具需包含类型、名称、描述、参数schema等信息，替代了旧的 functions 参数。
    tools=None,

    # 可选：返回每个 token 位置的最可能 token 数量，取值范围 0-20。
    # 需配合 logprobs=True 使用，设置为 N 时返回 N 个最可能的 token 及其对数概率。
    top_logprobs=None,

    # 可选：核采样参数，取值范围 (0, 1]。
    # 模型仅考虑累计概率质量达到 top_p 的 token，例如 0.1 表示仅考虑前 10% 概率的 token。
    # 是 temperature 的替代方案，建议仅调整其中一个。
    top_p=None,

    # 可选：已被 safety_identifier 和 prompt_cache_key 替代。
    # 终端用户的稳定标识符，用于提升缓存命中率和检测滥用行为。
    user=None,

    # 可选：模型响应的详细程度约束。
    # 可选值：low/medium/high，低值生成更简洁的响应，高值生成更详细的响应。
    verbosity=None,

    # 可选：网络搜索工具配置，用于让模型搜索网络获取相关结果辅助生成响应。
    # 参考 OpenAI 网络搜索工具文档了解具体配置项。
    web_search_options=None,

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

# 创建多轮对话补全
response = client.chat.completions.create(
    model="mimo-v2-flash",
    messages=[
        {"role": "system", "content": "You are a zoologist."},
        {"role": "user", "content": "What is a dog? Please answer in one sentence."}
    ]
)

print(response.choices[0].message.content)

"""
# 表示一次完整的ChatGPT（OpenAI）聊天补全响应对象
ChatCompletion(
    # 本次请求的唯一标识符，用于追踪和排查问题
    id='13dc3067617243d6a9c64a3d27b22449',
    # 响应结果列表（通常只有一个结果，批量请求时会有多个）
    choices=[
        # 单个响应结果对象
        Choice(
            # 完成原因：stop表示正常结束，length表示达到令牌限制，function_call表示调用函数等
            finish_reason='stop',
            # 结果在choices列表中的索引位置（批量请求时区分不同结果）
            index=0,
            # 对数概率信息，用于评估模型输出的置信度（None表示未返回该信息）
            logprobs=None,
            # 核心的消息对象，包含模型返回的内容
            message=ChatCompletionMessage(
                # 模型生成的核心文本内容：关于狗的定义描述
                content='A dog is a domesticated carnivorous mammal (*Canis lupus familiaris*) that belongs to the family Canidae and is closely related to wolves, foxes, and jackals.',
                # 拒绝信息：None表示模型未拒绝回答（当内容违规时会有拒绝说明）
                refusal=None,
                # 消息角色：assistant表示是模型的回复（user是用户提问，system是系统提示）
                role='assistant',
                # 注解信息：扩展的元数据（None表示无额外注解）
                annotations=None,
                # 音频相关内容：None表示本次响应无音频数据
                audio=None,
                # 函数调用信息：None表示本次响应未调用函数
                function_call=None,
                # 工具调用信息：None表示本次响应未调用外部工具
                tool_calls=None
            ),
            # 参考信息：None表示无额外参考数据
            refs=None,
            # 服务等级：None表示使用默认服务等级
            service_tier=None
        )
    ],
    # 响应创建的时间戳（Unix时间，单位：秒），1772699770对应具体的日期时间
    created=1772699770,
    # 本次使用的模型名称：mimo-v2-flash（非官方标准模型名，可能是自定义/第三方模型）
    model='mimo-v2-flash',
    # 对象类型标识：chat.completion表示这是聊天补全类型的响应
    object='chat.completion',
    # 服务等级（重复字段，兼容不同版本返回格式）
    service_tier=None,
    # 系统指纹：用于标识模型版本和环境的唯一值（None表示未返回）
    system_fingerprint=None,
    # 令牌使用统计信息，用于计费和限流
    usage=CompletionUsage(
        # 模型生成回复所使用的令牌数量：41个
        completion_tokens=41,
        # 用户输入提示所使用的令牌数量：30个
        prompt_tokens=30,
        # 本次请求总共使用的令牌数量：71个（prompt_tokens + completion_tokens）
        total_tokens=71,
        # 补全令牌的详细统计：None表示无额外细节
        completion_tokens_details=None,
        # 提示令牌的详细统计信息对象
        prompt_tokens_details=PromptTokensDetails(
            # 音频令牌数量：None表示无音频相关令牌
            audio_tokens=None,
            # 缓存令牌数量：0表示本次请求未使用缓存令牌
            cached_tokens=0
        ),
        # 推理令牌数量：0表示本次请求未产生推理相关令牌消耗
        reasoning_tokens=0,
        # 输入令牌的详细信息：仅包含缓存令牌数量（0）
        input_tokens_details={'cached_tokens': 0},
        # 输出令牌数量：41个（与completion_tokens一致，兼容不同版本）
        output_tokens=41,
        # 输入令牌数量：30个（与prompt_tokens一致，兼容不同版本）
        input_tokens=30
    )
)
"""
