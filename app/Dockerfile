FROM python:3.13-slim
WORKDIR /service
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
COPY templates templates
COPY static static
USER 10001
EXPOSE 8888
CMD ["python", "main.py"]
