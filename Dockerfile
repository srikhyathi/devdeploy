# Stretch Goal: use a slim base image to keep the image small
FROM python:3.12-slim

WORKDIR /app

# Copy dependency file first to leverage Docker layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY app.py .

EXPOSE 8000

CMD ["python", "app.py"]
