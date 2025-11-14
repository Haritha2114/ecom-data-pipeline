import os
from faker import Faker
import random
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

# Set random seed for reproducibility (optional)
random.seed(42)
Faker.seed(42)

# Generate data counts
NUM_CUSTOMERS = random.randint(500, 1000)
NUM_PRODUCTS = random.randint(500, 1000)
NUM_ORDERS = random.randint(500, 1000)

# E-commerce categories
CATEGORIES = [
    'Electronics', 'Clothing', 'Home & Garden', 'Books', 'Sports & Outdoors',
    'Toys & Games', 'Health & Beauty', 'Automotive', 'Food & Beverages', 'Pet Supplies'
]

# Order statuses
ORDER_STATUSES = ['pending', 'processing', 'shipped', 'delivered', 'cancelled']

# Payment methods
PAYMENT_METHODS = ['Credit Card', 'Debit Card', 'PayPal', 'Bank Transfer', 'Cash on Delivery']

# Generate Customers
print("Generating customers...")
customers = []
for i in range(1, NUM_CUSTOMERS + 1):
    customers.append({
        'customer_id': i,
        'name': fake.name(),
        'email': fake.email(),
        'phone': fake.phone_number(),
        'city': fake.city(),
        'signup_date': fake.date_between(start_date='-2y', end_date='today').strftime('%Y-%m-%d')
    })

# Generate Products
print("Generating products...")
products = []
for i in range(1, NUM_PRODUCTS + 1):
    products.append({
        'product_id': i,
        'product_name': fake.catch_phrase() + ' ' + random.choice(['Pro', 'Premium', 'Standard', 'Deluxe', 'Basic']),
        'category': random.choice(CATEGORIES),
        'price': round(random.uniform(10.0, 500.0), 2)
    })

# Generate Orders (with valid customer_id references)
print("Generating orders...")
orders = []
customer_ids = [c['customer_id'] for c in customers]
for i in range(1, NUM_ORDERS + 1):
    orders.append({
        'order_id': i,
        'customer_id': random.choice(customer_ids),
        'order_date': fake.date_between(start_date='-1y', end_date='today').strftime('%Y-%m-%d'),
        'status': random.choice(ORDER_STATUSES)
    })

# Generate Order Items (with valid order_id and product_id references)
print("Generating order items...")
order_items = []
order_item_id = 1
order_ids = [o['order_id'] for o in orders]
product_ids = [p['product_id'] for p in products]
product_prices = {p['product_id']: p['price'] for p in products}

for order_id in order_ids:
    # Each order has 1-5 items
    num_items = random.randint(1, 5)
    for _ in range(num_items):
        product_id = random.choice(product_ids)
        quantity = random.randint(1, 10)
        price = product_prices[product_id]
        subtotal = round(quantity * price, 2)
        
        order_items.append({
            'order_item_id': order_item_id,
            'order_id': order_id,
            'product_id': product_id,
            'quantity': quantity,
            'subtotal': subtotal
        })
        order_item_id += 1

# Generate Payments (with valid order_id references)
print("Generating payments...")
payments = []
payment_id = 1
for order in orders:
    # Each order has one payment
    # Calculate total amount from order_items
    order_total = sum(
        item['subtotal'] 
        for item in order_items 
        if item['order_id'] == order['order_id']
    )
    
    if order_total > 0:  # Only create payment if order has items
        payment_date = datetime.strptime(order['order_date'], '%Y-%m-%d') + timedelta(days=random.randint(0, 3))
        payments.append({
            'payment_id': payment_id,
            'order_id': order['order_id'],
            'payment_method': random.choice(PAYMENT_METHODS),
            'amount': round(order_total, 2),
            'payment_date': payment_date.strftime('%Y-%m-%d')
        })
        payment_id += 1

# Write to CSV files
print("Writing CSV files...")

# Customers CSV
with open('data/customers.csv', 'w', newline='', encoding='utf-8') as f:
    f.write('customer_id,name,email,phone,city,signup_date\n')
    for customer in customers:
        f.write(f"{customer['customer_id']},{customer['name']},{customer['email']},{customer['phone']},{customer['city']},{customer['signup_date']}\n")

# Products CSV
with open('data/products.csv', 'w', newline='', encoding='utf-8') as f:
    f.write('product_id,product_name,category,price\n')
    for product in products:
        f.write(f"{product['product_id']},{product['product_name']},{product['category']},{product['price']}\n")

# Orders CSV
with open('data/orders.csv', 'w', newline='', encoding='utf-8') as f:
    f.write('order_id,customer_id,order_date,status\n')
    for order in orders:
        f.write(f"{order['order_id']},{order['customer_id']},{order['order_date']},{order['status']}\n")

# Order Items CSV
with open('data/order_items.csv', 'w', newline='', encoding='utf-8') as f:
    f.write('order_item_id,order_id,product_id,quantity,subtotal\n')
    for item in order_items:
        f.write(f"{item['order_item_id']},{item['order_id']},{item['product_id']},{item['quantity']},{item['subtotal']}\n")

# Payments CSV
with open('data/payments.csv', 'w', newline='', encoding='utf-8') as f:
    f.write('payment_id,order_id,payment_method,amount,payment_date\n')
    for payment in payments:
        f.write(f"{payment['payment_id']},{payment['order_id']},{payment['payment_method']},{payment['amount']},{payment['payment_date']}\n")

print(f"✓ Generated {len(customers)} customers")
print(f"✓ Generated {len(products)} products")
print(f"✓ Generated {len(orders)} orders")
print(f"✓ Generated {len(order_items)} order items")
print(f"✓ Generated {len(payments)} payments")
print("\nAll CSV files saved to /data folder!")