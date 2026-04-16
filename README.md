# RagHop

医疗知识问答系统，支持多知识库管理、文档导入、语义检索、联网搜索和多跳推理问答。

## 环境

建议使用 Python 3.10：

```powershell
conda create -n raghop python=3.10
conda activate raghop
pip install -r requirements.txt
```

## 配置

复制 `.env.example` 为 `.env`，或直接设置系统环境变量：

```text
DASHSCOPE_API_KEY=your_dashscope_key
BING_SEARCH_API_KEY=your_bing_search_key
```

`DASHSCOPE_API_KEY` 用于大模型、向量化和重排序；`BING_SEARCH_API_KEY` 用于正式联网搜索 API。

## 运行

```powershell
python rag.py
```

默认 Gradio 服务地址通常为：

```text
http://127.0.0.1:7860
```

## 支持的导入格式

- txt
- pdf
- docx
- xlsx
- xls
