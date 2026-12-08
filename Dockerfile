FROM python:3.12-slim
WORKDIR /app
COPY . .
ENV PORT=4001
EXPOSE 4001
CMD ["python", "main.py"]
