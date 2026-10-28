import sqlite3

# Connect to the database (creates 'shop.db' if it doesn't exist)
conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

# 1. Create a table called products with columns: id, name (TEXT), and price (INTEGER)
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER
    )
"""
)

# 2. Add at least 3 products (for example: "Tea", 10)
sample_products = [("Tea", 10), ("Coffee", 25), ("Sandwich", 50), ("Water", 15)]

cursor.executemany(
    "INSERT INTO products (name, price) VALUES (?, ?)", sample_products
)
conn.commit()

# 3. Read and print all products
print("--- All Products ---")
cursor.execute("SELECT * FROM products")
all_products = cursor.fetchall()

for product in all_products:
    print(f"ID: {product[0]} | Name: {product[1]} | Price: {product[2]}")

print("\n" + "=" * 30 + "\n")

# 4. Bonus: print only the products with a price greater than 20
print("--- Products with price > 20 ---")
cursor.execute("SELECT * FROM products WHERE price > ?", (20,))
expensive_products = cursor.fetchall()

for product in expensive_products:
    print(f"ID: {product[0]} | Name: {product[1]} | Price: {product[2]}")

# Close the database connection
conn.close()