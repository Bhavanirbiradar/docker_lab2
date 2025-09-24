FROM python:3.10-slim

WORKDIR /app

COPY cpuload.py .

CMD ["python", "cpuload.py"]

