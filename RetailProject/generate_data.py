import csv
import random
from datetime import datetime, timedelta

products = ["Laptop", "Mobile", "Headphones", "Keyboard", "Mouse", "Monitor", "Tablet"]
categories = ["Electronics", "Accessories", "Electronics", "Accessories"]
cities = ["Chennai", "Bangalore", "Mumbai", "Delhi", "Hyderabad", "Coimbatore"]

with open("retail_sales.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "OrderID", "Date", "Product", "Category",
        "Quantity", "Price", "TotalSales", "City"
    ])

    start_date = datetime(2025, 1, 1)

    for i in range(1, 100001):
        product = random.choice(products)
        category = "Electronics" if product in ["Laptop", "Mobile", "Monitor", "Tablet"] else "Accessories"
        quantity = random.randint(1, 10)
        price = random.randint(100, 80000)
        total = quantity * price
        date = start_date + timedelta(days=random.randint(0, 364))
        city = random.choice(cities)

        writer.writerow([
            i,
            date.strftime("%Y-%m-%d"),
            product,
            category,
            quantity,
            price,
            total,
            city
        ])

print("Retail dataset created successfully!")
print("Total records: 100000")