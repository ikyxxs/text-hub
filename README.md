# TextHub - 云剪贴板

[English](README_EN.md) | **中文**

一个基于 FastAPI + WebSocket 的实时云剪贴板应用，支持多设备间文本内容实时同步。

## ✨ 功能特性

- 🔄 **实时同步** - 基于 WebSocket 的实时双向通信
- 📋 **一键复制** - 快速复制内容到剪贴板
- 🔌 **自动重连** - 断线自动重连，指数退避策略
- 📱 **响应式设计** - 支持桌面和移动设备
- 🐳 **Docker 支持** - 一键部署到 Docker

## 🚀 快速开始

### 方式一：直接运行

```bash
# 安装依赖
pip install -r requirements.txt

# 运行应用
python main.py
```

### 方式二：使用 uvicorn

```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8080
```

### 方式三：Docker 部署

```bash
# 构建镜像
docker build -t texthub .

# 运行容器
docker run -d -p 8080:8080 texthub
```

访问 `http://localhost:8080` 即可使用。

## 📦 技术栈

| 技术 | 说明 |
|------|------|
| FastAPI | 现代高性能 Python Web 框架 |
| WebSocket | 实时双向通信协议 |
| Vue 3 | 渐进式 JavaScript 框架 |
| Tailwind CSS | 实用优先的 CSS 框架 |
| Docker | 容器化部署 |

## 📁 项目结构

```
text-hub/
├── main.py              # FastAPI 应用主文件
├── requirements.txt     # Python 依赖
├── Dockerfile           # Docker 配置
├── static/
│   └── index.html       # 前端页面
└── README.md            # 项目文档
```

## 🔧 配置说明

### 端口配置

默认端口为 `8080`，可通过以下方式修改：

```python
# main.py
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)  # 修改此处
```

### 日志级别

```python
logging.basicConfig(level=logging.INFO)  # 可改为 DEBUG, WARNING, ERROR
```

## 📄 License

本项目采用 [MIT License](LICENSE) 开源协议。
