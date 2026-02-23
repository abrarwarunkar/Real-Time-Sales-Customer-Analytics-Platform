FROM python:3.9-slim

# Install Java (required for Spark)
RUN apt-get update && \
    apt-get install -y default-jre && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy source code
COPY spark-jobs/ ./spark-jobs/

# Default command
CMD ["python", "spark-jobs/etl_job.py"]
