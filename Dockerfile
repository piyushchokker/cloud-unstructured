FROM downloads.unstructured.io/unstructured-io/unstructured:latest

WORKDIR /app

COPY app.py .

RUN pip install fastapi uvicorn

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]