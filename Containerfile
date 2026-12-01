FROM docker.io/library/python:3.11-slim

WORKDIR /app
COPY app.py .
RUN pip install --no-cache-dir flask psutil
EXPOSE 5000
CMD ["python" , "app.py"]
