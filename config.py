import os

if os.path.exists(".env"):
    with open(".env", "r", encoding="utf-8") as env_file:
        for line in env_file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


class Config():

    #retrievor参数
    topd = 3    #召回文章的数量
    topt = 6    #召回文本片段的数量
    maxlen = 128  #召回文本片段的长度
    topk = 5    #query召回的关键词数量
    bert_path = '/workspace/model/embedding/tao-8k'
    recall_way = 'keyword'  #召回方式 ,keyword,embed

    # official web search API config
    search_provider = "bing_api"  # bing_api first, then fallback to scraping if no key
    bing_search_api_key = os.getenv("BING_SEARCH_API_KEY", "")
    bing_search_endpoint = "https://api.bing.microsoft.com/v7.0/search"
    search_count = 5
    search_api_fallback = True

    #generator参数
    max_source_length = 767  #输入的最大长度
    max_target_length = 256  #生成的最大长度
    model_max_length = 1024  #序列最大长度
    
    #embedding API 参数 - 用于 text2vec.py
    use_api = True  # 是否使用API而非本地模型
    api_key = os.getenv("DASHSCOPE_API_KEY", "")
    base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    model_name = "qwen3-vl-embedding"
    dimensions = 1024
    batch_size = 10
    rerank_model = "qwen3-vl-rerank"
    use_rerank_api = True
    
    #LLM API 参数 - 用于 rag.py
    llm_api_key = os.getenv("DASHSCOPE_API_KEY", "")  # 与embedding共用同一个key
    llm_base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1"  # 与embedding共用同一个URL
    llm_model = "qwen-plus"  # 默认使用的LLM模型
    
    # 知识库配置
    kb_base_dir = "knowledge_bases"  # 知识库根目录
    default_kb = "default"  # 默认知识库名称
    
    # 输出目录配置 - 现在用作临时文件目录
    output_dir = "output_files"
