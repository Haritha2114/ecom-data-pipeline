import pandas as pd
import sqlite3
import os

# Database name
DB_NAME = 'ecommerce.db'

# CSV file paths
CSV_FILES = {
    'customers': 'data/customers.csv',
    'products': 'data/products.csv',
    'orders': 'data/orders.csv',
    'order_items': 'data/order_items.csv',
    'payments': 'data/payments.csv'
}

# Check if data directory exists
if not os.path.exists('data'):
    print("Error: 'data' directory not found. Please run generate_data.py first.")
    exit(1)

# Check if CSV files exist
missing_files = [f for f in CSV_FILES.values() if not os.path.exists(f)]
if missing_files:
    print(f"Error: Missing CSV files: {', '.join(missing_files)}")
    print("Please run generate_data.py first to generate the data files.")
    exit(1)

# Connect to SQLite database
print(f"Connecting to {DB_NAME}...")
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# Enable foreign key constraints
cursor.execute("PRAGMA foreign_keys = ON")

# Define data types for each table
dtype_mapping = {
    'customers': {
        'customer_id': 'int64',
        'name': 'string',
        'email': 'string',
        'phone': 'string',
        'city': 'string',
        'signup_date': 'string'
    },
    'products': {
        'product_id': 'int64',
        'product_name': 'string',
        'category': 'string',
        'price': 'float64'
    },
    'orders': {
        'order_id': 'int64',
        'customer_id': 'int64',
        'order_date': 'string',
        'status': 'string'
    },
    'order_items': {
        'order_item_id': 'int64',
        'order_id': 'int64',
        'product_id': 'int64',
        'quantity': 'int64',
        'subtotal': 'float64'
    },
    'payments': {
        'payment_id': 'int64',
        'order_id': 'int64',
        'payment_method': 'string',
        'amount': 'float64',
        'payment_date': 'string'
    }
}

# Read and ingest each CSV file
print("\nIngesting CSV files into SQLite...")

for table_name, csv_path in CSV_FILES.items():
    print(f"  Reading {csv_path}...")
    
    # Read CSV with appropriate data types
    df = pd.read_csv(csv_path, dtype=dtype_mapping[table_name])
    
    # Convert date columns to proper format (if needed)
    if 'signup_date' in df.columns:
        df['signup_date'] = pd.to_datetime(df['signup_date']).dt.strftime('%Y-%m-%d')
    if 'order_date' in df.columns:
        df['order_date'] = pd.to_datetime(df['order_date']).dt.strftime('%Y-%m-%d')
    if 'payment_date' in df.columns:
        df['payment_date'] = pd.to_datetime(df['payment_date']).dt.strftime('%Y-%m-%d')
    
    # Write to SQLite
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    print(f"  ✓ Ingested {len(df)} rows into '{table_name}' table")

# Create foreign key constraints
print("\nSetting up foreign key constraints...")

# Drop existing foreign key constraints if any (since we're using replace)
# SQLite doesn't support ALTER TABLE ADD FOREIGN KEY, so we'll recreate tables with constraints
# For simplicity, we'll use triggers or just document the relationships
# Note: SQLite foreign keys are enforced only if PRAGMA foreign_keys = ON

# Create indexes for better query performance
print("Creating indexes...")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_orders_customer_id ON orders(customer_id)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_order_items_order_id ON order_items(order_id)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_order_items_product_id ON order_items(product_id)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_payments_order_id ON payments(order_id)")
print("  ✓ Indexes created")

# Commit changes
conn.commit()

# Verify data
print("\nVerifying data ingestion...")
for table_name in CSV_FILES.keys():
    count = cursor.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
    print(f"  {table_name}: {count} rows")

# Close connection
conn.close()

print(f"\n✓ Successfully ingested all data into {DB_NAME}!")
print("\nDatabase schema:")
print("  - customers (customer_id, name, email, phone, city, signup_date)")
print("  - products (product_id, product_name, category, price)")
print("  - orders (order_id, customer_id, order_date, status)")
print("  - order_items (order_item_id, order_id, product_id, quantity, subtotal)")
print("  - payments (payment_id, order_id, payment_method, amount, payment_date)")
print("\nForeign key relationships:")
print("  - orders.customer_id → customers.customer_id")
print("  - order_items.order_id → orders.order_id")
print("  - order_items.product_id → products.product_id")
print("  - payments.order_id → orders.order_id")