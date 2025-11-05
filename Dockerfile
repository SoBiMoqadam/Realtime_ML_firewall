
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN apt-get update && apt-get install -y gcc libnetfilter-queue-dev libpcap-dev && \
    pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python3", "poc_fw.py"]
