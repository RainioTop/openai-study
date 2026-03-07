from base_client import client

# 文生图， 支持 /v1/images/generations 端点
response = client.images.generate(
    model="doubao-seedream-5-0-260128",
    prompt="一幅治愈系水彩画，春日樱花树下的橘猫，淡蓝色天空，细节丰富",
    n=1,  # 生成数量
    size="2K",  # 图片尺寸
    response_format="url"  # 返回格式：url（临时链接）或 b64_json（Base64 编码）
)

print(response.data[0].url)
"""
ImagesResponse(
    created=1772792886,
    background=None,
    data=[
        Image(
            b64_json=None,
            revised_prompt=None,
            url='https://ark-common-storage-prod-ap-southeast-1.tos-ap-southeast-1.volces.com/seedream/3001200797/2026-03-06/kI11-z9lnEX-7QyP2HB60.jpeg?X-Tos-Algorithm=TOS4-HMAC-SHA256&X-Tos-Content-Sha256=UNSIGNED-PAYLOAD&X-Tos-Credential=AKLTYjg3ZjNlOGM0YzQyNGE1MmI2MDFiOTM3Y2IwMTY3OTE%2F20260306%2Ftos-ap-southeast-1.volces.com%2Ftos%2Frequest&X-Tos-Date=20260306T102806Z&X-Tos-Expires=604800&X-Tos-SignedHeaders=host&X-Tos-Signature=dd8104ccca433049281d86d2d52c8a30ec147d08be020b3c2d98b07988761026',
            size='2k'
        )
    ],
    output_format=None,
    quality=None,
    size=None,
    usage=Usage(
        input_tokens=None,
        input_tokens_details=None,
        output_tokens=17800,
        total_tokens=17800,
        output_tokens_details=None,
        generated_images=1
    ),
    model='doubao-seedream-5-0-260128'
)
"""
