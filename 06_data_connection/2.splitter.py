from typing import List
from langchain_core.documents import Document

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    CharacterTextSplitter,
    MarkdownHeaderTextSplitter,
    Language
)


def split_text(
        text: str,
        content_type: str = "general",  # 可选: general, markdown, python, code, char
        chunk_size: int = 500,
        chunk_overlap: int = 50,
        **kwargs
) -> List[Document]:
    # 1. Markdown 分割 (按标题层级)
    if content_type == "markdown":
        print(f"[Info] Using MarkdownHeaderTextSplitter")
        # 允许自定义 headers_to_split_on，否则用默认
        headers_to_split_on = kwargs.pop(
            "headers_to_split_on",
            [("#", "Header 1"), ("##", "Header 2"), ("###", "Header 3")]
        )
        splitter = MarkdownHeaderTextSplitter(
            headers_to_split_on=headers_to_split_on,
            **kwargs
        )
        # 注意：MarkdownHeaderTextSplitter 的 split_text 返回 List[Document]
        docs = splitter.split_text(text)

        # 如果用户还指定了 chunk_size，通常建议在按标题切完后，再进行二次切分
        # 防止单个标题下的内容过长
        if kwargs.get("enable_recursive_after_markdown", True):
            if chunk_size > 0:
                print(f"[Info] Performing secondary recursive split on Markdown chunks (size: {chunk_size})")
                sub_splitter = RecursiveCharacterTextSplitter(
                    chunk_size=chunk_size,
                    chunk_overlap=chunk_overlap
                )
                # 把已经按标题切好的 docs 再切一遍
                docs = sub_splitter.split_documents(docs)

    # 2. Python 代码分割
    elif content_type in ["python", "code"]:
        print(f"[Info] Using RecursiveCharacterTextSplitter for Python")
        splitter = RecursiveCharacterTextSplitter.from_language(
            language=Language.PYTHON,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            **kwargs
        )
        docs = splitter.create_documents([text])

    # 3. 简单字符分割
    elif content_type == "char":
        print(f"[Info] Using CharacterTextSplitter")
        separator = kwargs.pop("separator", "\n")
        splitter = CharacterTextSplitter(
            separator=separator,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            **kwargs
        )
        docs = splitter.create_documents([text])

    # 4. 通用递归分割 (默认 / General)
    else:
        print(f"[Info] Using RecursiveCharacterTextSplitter (General/Chinese)")
        # 针对中文优化的分隔符列表
        separators = kwargs.pop(
            "separators",
            ["\n\n", "\n", "。", "！", "？", "，", " ", ""]
        )
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=separators,
            **kwargs
        )
        docs = splitter.create_documents([text])

    print(f"[Success] Split into {len(docs)} chunks.")
    return docs


# ============================================= 示例使用 (Main) =============================================
if __name__ == "__main__":
    # 示例 1: 普通中文文本
    print("\n=== 测试 1: 普通中文文本 ===")
    text_general = """
    LangChain 是一个强大的框架。
    它用于构建 LLM 应用。
    RAG 是其中一种模式。它可以结合知识库。
    让我们开始编写代码吧。
    """
    docs_general = split_text(text_general, content_type="general", chunk_size=50, chunk_overlap=10)
    for i, d in enumerate(docs_general):
        print(f"[{i}]: {d.page_content}")

    # 示例 2: Markdown 文本
    print("\n=== 测试 2: Markdown 文本 ===")
    text_md = """
    # 标题 1
    这是标题 1 下面的内容，非常长的一段内容。
    ## 标题 2
    这是标题 2 下面的内容。
    ### 标题 3
    这是更深层级的内容。
    """
    docs_md = split_text(text_md, content_type="markdown", chunk_size=100)
    for i, d in enumerate(docs_md):
        print(f"[{i}]: {d.page_content} (Meta: {d.metadata})")

    # 示例 3: Python 代码
    print("\n=== 测试 3: Python 代码 ===")
    text_code = """
    def hello_world():
        print("Hello")
        print("World")

    class MyAgent:
        def __init__(self, name):
            self.name = name

        def run(self):
            return f"Agent {self.name} is running."
    """
    docs_code = split_text(text_code, content_type="python", chunk_size=100)
    for i, d in enumerate(docs_code):
        print(f"[{i}]:\n{d.page_content}")
