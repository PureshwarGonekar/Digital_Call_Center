FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

# Install build dependencies if needed (e.g. for some python packages)
RUN apt-get update && apt-get install -y gcc python3-dev \
    && pip install --no-cache-dir -r requirements.txt \
    && apt-get clean

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
