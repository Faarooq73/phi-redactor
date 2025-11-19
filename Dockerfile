FROM python:3.11-slim

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

ENV LOCAL_ONLY_MODE=True

EXPOSE 8000

CMD ["uvicorn", "api.server:app", "--host", "127.0.0.1", "--port", "8000"]
    