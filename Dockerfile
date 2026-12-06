FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY docker.py .
CMD ["uvicorn", "docker:app", "--host", "0.0.0.0", "--port", "5000"]