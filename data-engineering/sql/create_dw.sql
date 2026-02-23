-- Connect to sales_db (default)

CREATE SCHEMA IF NOT EXISTS analytics;

CREATE TABLE IF NOT EXISTS analytics.dim_customers (
    customer_id BIGINT PRIMARY KEY,
    name VARCHAR(255),
    email VARCHAR(255),
    created_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS analytics.dim_products (
    product_id BIGINT PRIMARY KEY,
    name VARCHAR(255),
    category VARCHAR(255),
    price DECIMAL(19, 2)
);

CREATE TABLE IF NOT EXISTS analytics.fact_sales (
    order_id BIGINT PRIMARY KEY,
    customer_id BIGINT,
    total_amount DECIMAL(19, 2),
    order_date TIMESTAMP,
    status VARCHAR(50)
);

-- Aggregated table for faster analytics API
CREATE TABLE IF NOT EXISTS analytics.daily_revenue (
    date DATE PRIMARY KEY,
    total_revenue DECIMAL(19, 2)
);
