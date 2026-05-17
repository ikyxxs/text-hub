import logging
from typing import Set

import uvicorn
from fastapi import FastAPI, WebSocket
from starlette.staticfiles import StaticFiles
from starlette.websockets import WebSocketDisconnect

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI()

# 使用类型注解
users: Set[WebSocket] = set()

data: str = ''


@app.get("/get")
async def get_data():
    global data
    logger.info("GET /get - 返回当前数据")
    return data


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    users.add(websocket)
    logger.info(f"新 WebSocket 连接，当前连接数: {len(users)}")
    global data
    try:
        # 发送当前数据给新连接的客户端
        await websocket.send_text(data)
        while True:
            data = await websocket.receive_text()
            logger.info(f"收到消息，长度: {len(data)}")
            await broadcast(data)
    except WebSocketDisconnect:
        # 使用 discard 安全移除，不存在也不会报错
        users.discard(websocket)
        logger.info(f"WebSocket 断开连接，当前连接数: {len(users)}")
    except Exception as e:
        # 处理其他异常
        users.discard(websocket)
        logger.error(f"WebSocket 错误: {e}，当前连接数: {len(users)}")


async def broadcast(message: str):
    """
    广播消息给所有连接的客户端
    自动移除断开或发送失败的连接
    """
    if not users:
        return
    
    disconnected = set()
    for user in users:
        try:
            await user.send_text(message)
        except Exception as e:
            # 记录发送失败的连接
            logger.warning(f"发送消息失败: {e}")
            disconnected.add(user)
    
    # 移除断开的连接
    if disconnected:
        users.difference_update(disconnected)
        logger.info(f"移除了 {len(disconnected)} 个断开的连接，当前连接数: {len(users)}")


app.mount("/", StaticFiles(directory="static", html=True), name="static")


if __name__ == "__main__":
    # 直接运行 python main.py 启动应用
    uvicorn.run(app, host="0.0.0.0", port=8080, log_level="info")
