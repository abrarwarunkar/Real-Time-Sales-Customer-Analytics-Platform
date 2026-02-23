from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as _sum, to_date

import os

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("SalesAnalyticsETL") \
    .config("spark.jars.packages", "org.postgresql:postgresql:42.6.0") \
    .getOrCreate()

# Database Config
db_host = os.getenv("DB_HOST", "localhost")
db_url = f"jdbc:postgresql://{db_host}:5432/sales_db"
db_props = {
    "user": "admin",
    "password": "password",
    "driver": "org.postgresql.Driver"
}

print("Reading data from Transactional DB...")
# Read from Transactional Schema (public or transactional)
# Note: In our init.sql we didn't explicitly set schema for tables in backend, 
# so they are likely in 'public' unless we configured hibernate.default_schema
# We'll assume 'public' for now based on default postgres behavior, 
# but check application.properties 'currentSchema=transactional'. 
# Ah, we set currentSchema=transactional in URL.
customers_df = spark.read.jdbc(db_url, "transactional.customers", properties=db_props)
products_df = spark.read.jdbc(db_url, "transactional.products", properties=db_props)
orders_df = spark.read.jdbc(db_url, "transactional.orders", properties=db_props)

print("Data Read. Counts:")
print(f"Customers: {customers_df.count()}")
print(f"Orders: {orders_df.count()}")

# --- Transformations ---

# 1. DimCustomers
dim_customers = customers_df.select(
    col("id").alias("customer_id"),
    col("name"),
    col("email"),
    col("created_at")
)

# 2. DimProducts
dim_products = products_df.select(
    col("id").alias("product_id"),
    col("name"),
    col("category"),
    col("price")
)

# 3. FactSales
fact_sales = orders_df.select(
    col("id").alias("order_id"),
    col("customer_id"),
    col("total_amount"),
    col("order_date"),
    col("status")
)

# 4. Aggregations (Daily Revenue)
daily_revenue = fact_sales.withColumn("date", to_date(col("order_date"))) \
    .groupBy("date") \
    .agg(_sum("total_amount").alias("total_revenue"))

# --- Load to Data Warehouse (Analytics Schema) ---
print("Writing to Data Warehouse...")

mode = "overwrite" # Or "append"

dim_customers.write.jdbc(db_url, "analytics.dim_customers", mode=mode, properties=db_props)
dim_products.write.jdbc(db_url, "analytics.dim_products", mode=mode, properties=db_props)
fact_sales.write.jdbc(db_url, "analytics.fact_sales", mode=mode, properties=db_props)
daily_revenue.write.jdbc(db_url, "analytics.daily_revenue", mode=mode, properties=db_props)

print("ETL Job Completed successfully.")
spark.stop()
