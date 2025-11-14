# Synthetic E-commerce Data Pipeline

**Data Generation → SQLite Ingestion → SQL Queries**

A data pipeline that generates synthetic e-commerce data, ingests it into SQLite, and provides SQL queries for analysis.

## Quick Start

1. Install dependencies:
pip install faker pandas2. Generate synthetic data:
python generate_data.py3. Ingest into SQLite:
python ingest_to_sqlite.py4. Query the database:h
sqlite3 ecommerce.db < join_query.sql## Project Files

- `generate_data.py` - Creates 5 CSV files (customers, products, orders, order_items, payments) in `/data` folder
- `ingest_to_sqlite.py` - Loads CSVs into `ecommerce.db` SQLite database
- `join_query.sql` - Multi-table SQL query for reporting

## Database Schema

- **customers** → **orders** → **order_items** → **products**
- **orders** → **payments**

## Output

- CSV files: `data/*.csv` (500-1000 rows each)
- Database: `ecommerce.db` with 5 tables
- Query results: Customer orders with product and payment details

---

*Synthetic Ecommerce Pipeline: Data Generation → SQLite Ingestion → SQL Queries*

Generate synthetic data:
python generate_data.py
Ingest into SQLite:
python ingest_to_sqlite.py
Query the database:
sqlite3 ecommerce.db < join_query.sql
Project Files
generate_data.py - Creates 5 CSV files (customers, products, orders, order_items, payments) in /data folder
ingest_to_sqlite.py - Loads CSVs into ecommerce.db SQLite database
join_query.sql - Multi-table SQL query for reporting
Database Schema
customers → orders → order_items → products
orders → payments
Output
CSV files: data/*.csv (500-1000 rows each)
Database: ecommerce.db with 5 tables
Query results: Customer orders with product and payment details
Synthetic Ecommerce Pipeline: Data Generation → SQLite Ingestion → SQL Queries
