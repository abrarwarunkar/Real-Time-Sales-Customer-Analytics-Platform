# Real-Time Sales & Customer Analytics Platform

A production-style system where a Java Backend generates & serves data, and Data Engineering pipelines process, analyze, and store it.

## Architecture

1.  **Backend (Transactional)**: Java Spring Boot app handling Orders, Customers, and Products. Stores data in PostgreSQL.
2.  **Data Engineering**: Spark (PySpark) jobs process raw data, clean it, and aggregate it into a Data Warehouse (Star Schema).
3.  **Backend (Analytics)**: Java APIs serve analytic insights (e.g., Daily Revenue) from the Warehouse.

## Directory Structure

- `backend/`: Java Spring Boot Application.
- `data-engineering/`: Python scripts for Spark Jobs and Data Ingestion.
- `infrastructure/`: Docker Compose for full stack.

## Prerequisites

- **Docker & Docker Compose**
- **Python 3.9+** (For running the ETL job locally)

## Getting Started

### 1. Start the System (DB + Backend)
The entire application stack (PostgreSQL and Java Backend) is containerized.

```bash
cd infrastructure/docker
docker-compose up -d --build
```
*Wait a few moments for the services to start.*

### 2. Verify Backend is Running
Check the status of the analytics API:
```bash
curl http://localhost:8080/api/analytics/status
# Expected: "Analytics Backend is Running."
```

### 3. Generate Data (Transactional)
Create some customers, products, and orders using the REST APIs.
*See `brain/walkthrough.md` for specific `curl` commands.*

### 4. Run Data Engineering Pipeline
The ETL job runs locally to process data from the DB.

**Install Dependencies:**
```bash
pip install -r data-engineering/requirements.txt
```

**Run Job:**
```bash
cd data-engineering/spark-jobs
python etl_job.py
```

### 5. View Analytics
After the ETL job completes, the analytics API will return data.
```bash
curl http://localhost:8080/api/analytics/daily-revenue
```
