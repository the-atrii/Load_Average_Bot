FROM python:3.8.18-slim

WORKDIR /app/pulsator_bot

COPY requirements.txt .

RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python detector.py
