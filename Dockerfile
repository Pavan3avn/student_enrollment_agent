FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY data.py tools.py prompts.py main.py demo_conversation.py ./

ENV PYTHONUNBUFFERED=1

CMD ["python", "main.py"]
