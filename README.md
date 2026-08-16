# AI 智能聊天（Streamlit 多模型对话应用）

一个基于 [Streamlit](https://streamlit.io) 的本地 Web 聊天应用：你可以为 AI 设定**昵称与人设**，在 **DeepSeek 云端模型** 和 **Ollama 本地模型** 之间自由切换，享受流式回复、会话保存与聊天记录管理。

## ✨ 功能特性

- 🎭 **自定义人设**：给 AI 起昵称、设定性格，系统提示词自动让模型带入角色
- 🔀 **多模型支持**：DeepSeek（API Key 接入）与 Ollama（本地大模型）一键切换
- ⚡ **流式输出**：回复逐字显示，并统计每次回答耗时
- 💾 **会话管理**：自动保存会话到本地 JSON（`sessions/` 目录），支持新建、加载、删除会话
- 🗑 **逐条删除**：可单独删除某一条聊天记录
- 🔒 **参数锁定**：人设 / 模型确认后锁定输入，修改需重新确认，防止误操作

## 🧱 技术栈

- Python 3.10+
- [Streamlit](https://streamlit.io)（Web 界面）
- [OpenAI Python SDK](https://github.com/openai/openai-python)（调用 DeepSeek 与 Ollama 的 OpenAI 兼容接口）

## 📁 项目结构

| 文件 | 说明 |
| --- | --- |
| `3delectdialog.py` | 主程序（最新版，**推荐运行入口**） |
| `1.py` / `2.py` | 早期迭代版本 |
| `deepseek_method.py` | DeepSeek 客户端与会话保存逻辑 |
| `ollama_mothod.py` | Ollama 客户端与会话保存逻辑 |
| `sessions/` | 会话存档目录（本地生成，已加入 `.gitignore`，不上传） |

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 选择模型提供方

**方案 A：DeepSeek（云端）**

1. 到 [DeepSeek 开放平台](https://platform.deepseek.com/) 创建 API Key；
2. 启动应用：`streamlit run 3delectdialog.py`
3. 在侧边栏「模型提供方」选择 `deep_seek`，粘贴 API Key，点确认。

**方案 B：Ollama（本地）**

1. 安装 [Ollama](https://ollama.com) 并拉取模型：

   ```bash
   ollama pull qwen2.5:7b   # 可换成你想要的模型
   ollama serve
   ```

2. 启动应用：`streamlit run 3delectdialog.py`
3. 在侧边栏选择 `ollama`，输入模型名称（如 `qwen2.5:7b`，需与 `ollama pull` 的名称一致），点确认。

### 3. 开始聊天

设置昵称和人设 → 确认 → 在页面底部输入框开始对话。所有会话都会自动保存在 `sessions/` 目录，可在侧边栏「历史会话」中随时切换。

## ❓ 这个项目属于 RAG 吗？

**严格来说不属于 RAG**（检索增强生成）。RAG 的核心流程是：

```
用户提问 → 从外部知识库【检索】相关内容 → 将检索结果【注入】提示词 → 模型基于检索结果【生成】回答
```

本项目目前做的是：

- 把「人设 + 完整对话历史」直接发给 LLM —— 这属于**多轮对话上下文（in-context）**，不是从外部知识库检索；
- `sessions/*.json` 只是把聊天记录保存下来供恢复会话使用，并不存在「检索 → 增强」的环节。

所以更准确的定位是：**多模型角色扮演聊天应用 / LLM 对话客户端**。

如果你想让项目升级成真正的 RAG，可以加入：

- 文档解析与文本切分（如 `langchain` / `llama_index`）
- 文本向量化 + 向量数据库（如 Chroma / FAISS）
- 检索 Top-K 相关片段并拼接到提示词中

## 🔒 安全提示

- **不要将 API Key 提交到仓库**：本仓库已通过 `.gitignore` 忽略 `api.txt` 与 `sessions/`；
- 如果你的 API Key 曾随历史提交推送到过 GitHub，请立即到 DeepSeek 平台**吊销并重新生成**；
- 建议将仓库设为私有，或使用 `.streamlit/secrets.toml` 管理密钥。

## 🛠 常见问题

- **运行报错缺模块**：执行 `pip install streamlit openai`
- **Ollama 提示「模型不存在」**：确认模型已 `ollama pull`，且输入名称完整（含 tag，如 `qwen2.5:7b`）
- **想修改默认人设**：修改 `3delectdialog.py` 中 `st.session_state.nick_name` 和 `st.session_state.character` 的初始值
- **「llama」选项没有反应**：侧边栏的 `llama` 选项目前是占位，尚未接入对应逻辑

## 📝 待办 / 规划

- [ ] 接入向量数据库与文档检索，升级为真正的 RAG 应用
- [ ] 补全 `llama`（LM Studio / llama.cpp）等更多模型提供方
- [ ] 使用 `.streamlit/secrets.toml` 管理 API Key，避免明文保存到会话 JSON
- [ ] 清理 `1.py` / `2.py` 等历史版本，统一维护单一入口
