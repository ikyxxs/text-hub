FROM python:3.12-slim

# 设置工作目录
WORKDIR /app

# 复制依赖文件
COPY requirements.txt .

# 安装项目依赖（合并为一层，减小镜像体积）
RUN pip3 install --no-cache-dir -r requirements.txt

# 将当前目录的内容复制到工作目录中
COPY . /app

# 开放端口
EXPOSE 8080

# 添加健康检查
HEALTHCHECK --interval=60s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/get')" || exit 1

# 运行应用程序
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]