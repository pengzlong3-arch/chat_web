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

