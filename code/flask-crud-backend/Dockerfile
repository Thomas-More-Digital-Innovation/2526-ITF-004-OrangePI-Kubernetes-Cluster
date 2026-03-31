# Use Python 3.14 slim image
FROM python:3.14-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    FLASK_APP=crudapp.py

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create a non-root user and database directory
RUN mkdir -p /app/data && \
    useradd -m -u 1000 flaskuser && \
    chown -R flaskuser:flaskuser /app /app/data

# Volume for SQLite persistence
VOLUME /app/data

# Switch to non-root user
USER flaskuser


# Expose port
EXPOSE 5001

# Run database migrations and start the application with Gunicorn
CMD ["sh", "-c", "flask db upgrade && exec gunicorn --bind 0.0.0.0:5001 --workers 4 --timeout 120 crudapp:app"]

