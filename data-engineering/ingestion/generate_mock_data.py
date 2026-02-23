import urllib.request
import json
import random
import time

BASE_URL = "http://localhost:8080/api"

def post_json(url, data):
    req = urllib.request.Request(
        url, 
        data=json.dumps(data).encode('utf-8'), 
        headers={'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode('utf-8'))

def create_customer(name, email):
    return post_json(f"{BASE_URL}/customers", {"name": name, "email": email})

def create_product(name, category, price):
    return post_json(f"{BASE_URL}/products", {"name": name, "category": category, "price": price})

def create_order(customer_id, product_ids):
    return post_json(f"{BASE_URL}/orders", {"customerId": customer_id, "productIds": product_ids})

def main():
    print("Generating Mock Data...")
    
    try:
        # 1. Customers
        customers = []
        for i in range(5):
            c = create_customer(f"User{i}", f"user{i}@example.com")
            customers.append(c)
            print(f"Created Customer: {c['name']}")

        # 2. Products
        products = []
        products.append(create_product("Laptop", "Electronics", 1200.00))
        products.append(create_product("Mouse", "Electronics", 25.00))
        products.append(create_product("Coffee Maker", "Home", 80.00))
        products.append(create_product("Desk Chair", "Furniture", 150.00))
        
        print(f"Created {len(products)} Products.")

        # 3. Orders
        for _ in range(10):
            customer = random.choice(customers)
            # Random bundle of products
            items = random.sample(products, k=random.randint(1, 3))
            item_ids = [p['id'] for p in items]
            
            order = create_order(customer['id'], item_ids)
            print(f"Created Order #{order['id']} for {customer['name']} - Total: {order['totalAmount']}")

        print("Data Generation Complete.")
    except Exception as e:
        print(f"Error generating data: {e}")
        print("Ensure the Backend is running on port 8080.")

if __name__ == "__main__":
    main()
