import os
from typing import List
from langchain_core.documents import Document

from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader,
    DirectoryLoader,
    UnstructuredExcelLoader,
    Docx2txtLoader,
    WebBaseLoader,
    SitemapLoader,
    CSVLoader,
    JSONLoader
)


def load_document(source: str, **kwargs) -> List[Document]:
    """
    通用加载器入口函数。

    Args:
        source: 文件路径、目录路径或URL
        **kwargs: 传递给特定加载器的参数 (如 encoding, jq_schema, glob 等)

    Returns:
        List[Document]: 加载后的文档列表
    """

    # 1. 判断是否为 URL
    if source.startswith("http://") or source.startswith("https://"):
        if "sitemap.xml" in source:
            print(f"[Info] Detected Sitemap URL: {source}")
            loader = SitemapLoader(source, **kwargs)
        else:
            print(f"[Info] Detected Web URL: {source}")
            loader = WebBaseLoader(source, **kwargs)

    # 2. 判断是否为目录
    elif os.path.isdir(source):
        print(f"[Info] Detected Directory: {source}")
        # 从 kwargs 中提取 glob 模式，默认为所有文件，或者仅 txt
        glob_pattern = kwargs.pop("glob", "**/*")
        loader = DirectoryLoader(source, glob=glob_pattern, **kwargs)

    # 3. 判断为文件，根据后缀名分发
    elif os.path.isfile(source):
        ext = os.path.splitext(source)[1].lower()
        print(f"[Info] Detected File: {source} (Extension: {ext})")

        if ext == ".txt":
            # 设置默认 encoding 为 utf-8，允许覆盖
            encoding = kwargs.pop("encoding", "utf-8")
            loader = TextLoader(source, encoding=encoding, **kwargs)

        elif ext == ".pdf":
            loader = PyPDFLoader(source, **kwargs)

        elif ext == ".docx":
            loader = Docx2txtLoader(source, **kwargs)

        elif ext in [".xlsx", ".xls"]:
            loader = UnstructuredExcelLoader(source, **kwargs)

        elif ext == ".csv":
            loader = CSVLoader(source, **kwargs)

        elif ext == ".json":
            # JSONLoader 通常必须指定 jq_schema，这里强制要求传入 kwargs
            if "jq_schema" not in kwargs:
                raise ValueError("For JSON files, you must specify 'jq_schema' in kwargs.")
            loader = JSONLoader(source, **kwargs)

        else:
            raise ValueError(f"Unsupported file extension: {ext}")

    else:
        raise FileNotFoundError(f"Source not found or cannot be identified: {source}")

    # 执行加载
    docs = loader.load()
    print(f"[Success] Loaded {len(docs)} documents.")
    return docs


if __name__ == "__main__":
    # 场景 1: 本地 TXT
    docs = load_document("data/example.txt")

    # 场景 2: 本地 PDF
    # docs = load_document("data/example.pdf")

    # 场景 3: 本地目录 (只扫描 txt)
    # docs = load_document("./data", glob="**/*.txt")

    # 场景 4: 网页 URL
    # docs = load_document("https://www.langchain.com/introduction")

    # 场景 5: Sitemap (注意：这可能会加载很多页面，注意流量)
    # docs = load_document("https://www.langchain.com/sitemap.xml")

    # 场景 6: CSV
    # docs = load_document("data/example.csv", source_column="id")

    # 场景 7: JSON (必须传 jq_schema)
    # docs = load_document(
    #     "data/example.json",
    #     jq_schema=".id",
    #     text_content=False
    # )

    # 简单的打印测试 (如果取消了上面某一个的注释)
    if docs:
        print("-" * 50)
        print(docs[0].metadata)
        print("-" * 50)
        print(docs[0].page_content[:200])
    pass
