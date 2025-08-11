
FROM python:3.10-slim

WORKDIR /app

COPY app.py requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

RUN mkdir logs

ENV APP_PORT=5000

CMD ["python", "app.py"]

