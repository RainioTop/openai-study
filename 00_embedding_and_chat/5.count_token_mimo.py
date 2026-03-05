from transformers import AutoTokenizer

"""
分词器核心文件下载说明（缺一不可，确保文件与模型版本匹配）：
1. 下载来源：需从模型的开源发布网站/仓库下载（如Hugging Face、ModelScope等）
2. 必需文件及作用：
   - tokenizer_config.json：分词器核心配置文件（定义分词规则、特殊token策略、模型适配参数）
   - tokenizer.json：Fast Tokenizer核心文件（包含完整分词规则和词汇表，优先加载）
   - vocab.json：词汇表文件（记录词与Token ID的映射关系，兼容传统分词器模式）
   - special_tokens_map.json：特殊Token映射文件（定义[CLS]/[SEP]/<pad>等特殊标记）
3. 存放要求：将上述4个文件直接放到指定文件夹下，无额外子目录
"""

# 配置本地tokenizer路径
local_tokenizer_path = "./MiMo-V2-Flash"

# 加载tokenizer并计算token数量
content = "What is a dog? Please answer in one sentence."
tokenizer = AutoTokenizer.from_pretrained(local_tokenizer_path, local_files_only=True)

# 编码：文本 -> Token ID列表, 返回的是模型可识别的Token ID数组，包含特殊Token（如[CLS]、[SEP]）
encoded_ids = tokenizer.encode(content)
token_count = len(encoded_ids)

# 解码：Token ID列表 -> 文本
# decode()参数说明：
# - skip_special_tokens=False：保留特殊Token（如[CLS]、<bos>等），便于查看完整分词结果
# - skip_special_tokens=True：仅还原纯文本内容，过滤特殊Token
decoded_text_with_special = tokenizer.decode(encoded_ids, skip_special_tokens=False)
decoded_text_without_special = tokenizer.decode(encoded_ids, skip_special_tokens=True)

print(f"原始文本: {content}")
print(f"编码后的Token ID列表: {encoded_ids}")
print(f"Token数量: {token_count}")
print(f"解码后的文本（含特殊Token）: {decoded_text_with_special}")
print(f"解码后的文本（不含特殊Token）: {decoded_text_without_special}")