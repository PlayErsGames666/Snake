FROM python:3.12-slim

WORKDIR /app

COPY Snake.py .

RUN pip install pygame

CMD ["python", "snake.py"]