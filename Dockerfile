FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . /app
EXPOSE 5200
CMD ["gunicorn", "--bind", "0.0.0.0:5200", "app:app", "--workers", "1", "--timeout", "120"]
