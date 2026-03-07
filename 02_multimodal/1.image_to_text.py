from base_client import client

# 图生文
response = client.chat.completions.create(
    model="qwen3.5-plus",
    messages=[{
        "role": "user",
        "content": [
            {
                "type": "text",
                "text": "介绍一下这幅图片。"
            }, {
                "type": "image_url",
                "image_url": {
                    "url": "https://cdn.pixabay.com/photo/2026/02/23/11/18/11-18-48-660_1280.jpg",  # 替换为实际图片链接 / data:image/[图片格式];base64,[Base64编码字符串] Base64编码图片
                    "detail": "auto"  # 可选：控制图片解析精度，默认 "auto"，可选 "low"/"high"
                }
            }
        ]
    }]
)
print(response.choices[0].message.content)
"""
ChatCompletion(
    id='chatcmpl-1703295e-f0f8-9f44-8662-65bbc3b05a17',
    choices=[
        Choice(
            finish_reason='stop',
            index=0,
            logprobs=None,
            message=ChatCompletionMessage(
                content='这是一张非常清新、唯美的花卉特写照片。以下是关于这幅图片的详细介绍：\n\n**1. 主体：盛开的雏菊**\n*   **花朵**：画面的绝对主角是一朵盛开的白色雏菊（Daisy）。它的花瓣洁白无瑕，层层叠叠地向外舒展，形态自然优美。有些花瓣微微卷曲，显得非常有生命力。\n*   **花蕊**：花朵的中心是鲜艳的黄色花蕊，由无数细小的管状花紧密排列而成，质感清晰，与白色的花瓣形成了鲜明的色彩对比。\n*   **花茎**：一根细长的绿色花茎从画面下方延伸上来，支撑着花朵。花茎上可以看到细微的纹理和绒毛，显得非常真实。\n\n**2. 背景与构图**\n*   **虚化效果（Bokeh）**：摄影师使用了大光圈拍摄，使得背景呈现出强烈的虚化效果。这种浅景深的手法完美地突出了前景的花朵，使其从背景中“跳”了出来。\n*   **色彩**：背景色彩丰富而柔和。左侧主要是深浅不一的绿色，暗示着草地或叶片；右侧和上方则融合了粉色、淡紫色和淡蓝色的光斑，可能是远处其他花朵或天空的倒影。这种梦幻般的背景色彩为画面增添了浪漫的气息。\n\n**3. 整体氛围**\n*   整幅图片给人一种**宁静、纯洁、充满生机**的感觉。\n*   柔和的光线洒在花瓣上，营造出一种温暖而舒适的氛围，让人联想到明媚的春日或初夏的清晨。\n\n总的来说，这是一张构图精美、色彩和谐的自然摄影作品，展现了大自然中微小生命的美丽。',
            refusal=None,
            role='assistant',
            annotations=None,
            audio=None,
            function_call=None,
            tool_calls=None,
            reasoning_content='用户希望我介绍这幅图片。\n\n1.  **主体识别**：图片的主体是一朵盛开的雏菊（Daisy）。\n2.  **细节观察**：\n    *   **花瓣**：白色的，细长，层层叠叠，看起来很干净、纯洁。有些花瓣微微卷曲。\n    *   **花蕊**：中间是明亮的黄色，由许多细小的管状花组成，质感明显。\n    *   **花茎**：绿色的，细长，从下方延伸上来，支撑着花朵。可以看到花茎上的细微纹理。\n3.  **背景分析**：\n    *   背景是虚化的（Bokeh效果），色彩丰富但柔和。\n    *   左侧主要是绿色，暗示着草地或叶子。\n    *   右侧和上方有粉色、紫色和淡蓝色的色块，可能是其他花朵或天空的反射。\n    *   这种虚化突出了前景的花朵。\n4.  **构图与光影**：\n    *   花朵位于画面中心略偏左的位置。\n    *   光线看起来很自然，柔和地照在花瓣上，营造出一种清新、宁静的氛围。\n    *   景深很浅，焦点完全集中在花蕊和花瓣上。\n5.  **情感/氛围**：\n    *   清新、自然、春天、希望、纯洁、宁静。\n\n**组织语言（中文）**：\n*   开头：这是一张特写照片，主角是一朵美丽的白色雏菊。\n*   描述花朵：白色的花瓣洁白无瑕，围绕着中心鲜艳的黄色花蕊。花蕊细节清晰可见。\n*   描述茎：绿色的花茎支撑着花朵。\n*   描述背景：背景被虚化处理，呈现出梦幻般的色彩（绿色、粉色、紫色），突出了主体。\n*   总结：整体给人一种清新、宁静、充满生机的感觉，很像春天的景象。\n\n**润色**：\n这就构成了一段完整的介绍。我会分层次来描述：主体、细节、背景、整体感觉。\n\n*   **主体**：一朵盛开的白色雏菊（或类似的菊科植物）。\n*   **细节**：花瓣洁白，花蕊金黄。\n*   **背景**：色彩斑斓的虚化背景。\n*   **意境**：清新自然。\n\n好了，准备输出。'
        )
    ],
    created=1772790931,
    model='qwen3.5-plus',
    object='chat.completion',
    service_tier=None,
    system_fingerprint=None,
    usage=CompletionUsage(
        completion_tokens=845,
        prompt_tokens=1096,
        total_tokens=1941,
        completion_tokens_details=CompletionTokensDetails(
            accepted_prediction_tokens=None,
            audio_tokens=None,
            reasoning_tokens=495,
            rejected_prediction_tokens=None,
            text_tokens=350
        ),
        prompt_tokens_details=PromptTokensDetails(
            audio_tokens=None,
            cached_tokens=None,
            image_tokens=1082,
            text_tokens=14
        )
    )
)
"""
