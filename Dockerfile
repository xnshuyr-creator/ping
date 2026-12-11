FROM python:3.12-slim

WORKDIR /app

COPY ping.py .

CMD ["python", "-u", "ping.py"]
