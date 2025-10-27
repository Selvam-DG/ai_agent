FROM python:3.11-slim

WORKDIR /app

#system dependencies
RUN apt-get update && apt-get install -y build-essential && rm -rf /var/lib/apt/lists/*

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#copy app code
COPY  app ./app
ENV PYTHONPATH=/app

EXPOSE 8082

CMD ["gunicorn", "app.main:app", "-w", "2",  "-b" , "0.0.0.0:8082", "--timeout", "120"]