# VideoAgent Studio

> AI 视频广告一键生成器 — 电信营业厅场景专用
> 基于 MoneyPrinterTurbo 改造，集成 DeepSeek Agent + Seedance 视频生成

## 功能

输入一句话（如"电信搞活动，进店领鸡蛋"），自动完成：

1. **Agent 创意生成** — DeepSeek Agent 多步推理，检索知识库，生成 6 个创意方案
2. **智能分镜脚本** — LLM-as-Judge 自评质量，输出分镜级 Seedance prompt
3. **AI 视频生成** — 调用火山引擎 Seedance API 生成视频画面
4. **后期处理** — Whisper 语音识别字幕 + FFmpeg 剪辑

## 技术栈

| 层 | 技术 |
|---|---|
| 前端 | Streamlit |
| 后端 | FastAPI |
| Agent | DeepSeek Function Calling (手写 while-loop) |
| RAG | ChromaDB + BGE 中文嵌入模型 |
| 视频生成 | 火山引擎 Seedance API |
| 字幕 | faster-whisper |
| 剪辑 | FFmpeg |
| 持久化 | SQLite |

## 快速开始

### 1. 安装

\\\ash
pip install -r requirements.txt
\\\

### 2. 配置 API Key

\\\ash
cp config.toml.example config.toml
\\\

编辑 config.toml，填入你的 API Key：

\\\	oml
[app]
deepseek_api_key = "sk-xxxxxxxx"        # DeepSeek API Key (https://platform.deepseek.com)
deepseek_base_url = ""                   # 留空或用中转站地址

[volcengine]
ark_api_key = "ark-xxxxxxxx"            # 火山引擎 ARK API Key (https://console.volcengine.com/ark)
ark_model_name = "doubao-seedance-1-0-pro-fast"
\\\

### 3. 启动

\\\ash
# 终端1：后端
python main.py

# 终端2：前端
streamlit run webui/quick_app.py --server.port 8502
\\\

打开 http://localhost:8502

### 4. 可选：Whisper 字幕

如需字幕功能，安装 faster-whisper：

\\\ash
pip install faster-whisper
\\\

## 项目结构

\\\
app/
├── services/
│   ├── agent.py          # Agent 循环引擎 (while-loop + Function Calling)
│   ├── llm.py            # LLM 调用 + Agent 创意生成
│   ├── tools.py          # 11 个 Agent 工具 (RAG/评估/安全/字幕/剪辑)
│   ├── judge.py          # LLM-as-Judge 内容质量评审
│   ├── guard.py          # 内容安全护栏 (15 个敏感词)
│   ├── rag.py            # ChromaDB 知识库检索
│   ├── database.py       # SQLite 持久化
│   ├── subtitle_generator.py  # Whisper 语音识别 → SRT
│   ├── video_editor.py   # FFmpeg 剪辑/拼接/字幕
│   └── evaluator.py      # 正则格式检查
├── controllers/v1/       # FastAPI 接口
└── config/               # 配置
webui/
└── quick_app.py          # Streamlit 前端 (4 阶段交互)
\\\

## License

MIT (继承自 MoneyPrinterTurbo)