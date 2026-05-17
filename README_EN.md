# TextHub - Cloud Clipboard

**中文** | [English](README_EN.md)

A real-time cloud clipboard application based on FastAPI + WebSocket, supporting real-time text synchronization across multiple devices.

## ✨ Features

- 🔄 **Real-time Sync** - Real-time bidirectional communication via WebSocket
- 📋 **One-click Copy** - Quick copy to clipboard
- 🔌 **Auto Reconnect** - Automatic reconnection with exponential backoff
- 📱 **Responsive Design** - Supports desktop and mobile devices
- 🐳 **Docker Support** - One-click deployment to Docker

## 🚀 Quick Start

### Option 1: Direct Run

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python main.py
```

### Option 2: Using uvicorn

```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8080
```

### Option 3: Docker Deployment

```bash
# Build image
docker build -t texthub .

# Run container
docker run -d -p 8080:8080 texthub
```

Visit `http://localhost:8080` to use the application.

## 📦 Tech Stack

| Technology | Description |
|------------|-------------|
| FastAPI | Modern high-performance Python web framework |
| WebSocket | Real-time bidirectional communication protocol |
| Vue 3 | Progressive JavaScript framework |
| Tailwind CSS | Utility-first CSS framework |
| Docker | Containerized deployment |

## 📁 Project Structure

```
text-hub/
├── main.py              # FastAPI application main file
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker configuration
├── static/
│   └── index.html       # Frontend page
└── README.md            # Project documentation
```

## 🔧 Configuration

### Port Configuration

Default port is `8080`, can be modified via:

```python
# main.py
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)  # Change here
```

### Log Level

```python
logging.basicConfig(level=logging.INFO)  # Can be DEBUG, WARNING, ERROR
```

## 📄 License

This project is licensed under the [MIT License](LICENSE).
