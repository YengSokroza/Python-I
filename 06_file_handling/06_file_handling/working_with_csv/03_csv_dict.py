import csv
from pathlib import Path

current_dir = Path(__file__).parent

file_path = current_dir / "products.csv"

data = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 899.99,
        "stock": 15,
        "category": {
            "id": 101,
            "name": "Electronics"
        },
        "supplier": {
            "name": "Tech Store",
            "city": "Phnom Penh"
        }
    },
    {
        "id": 2,
        "name": "Office Chair",
        "price": 120.50,
        "stock": 30,
        "category": {
            "id": 102,
            "name": "Furniture"
        },
        "supplier": {
            "name": "Modern Home",
            "city": "Siem Reap"
        }
    }
]

fields = ["id", "name", "price", "stock", "category", "supplier"]

with open(file_path, "w", newline="") as file:
    csv_writer = csv.DictWriter(file, fieldnames=fields)

    csv_writer.writeheader()

    for product in data:
        csv_writer.writerow({
            "id": product["id"],
            "name": product["name"],
            "price": product["price"],
            "stock": product["stock"],
            "category": product["category"]["name"], # Access a nested dictionary value
            "supplier": product["supplier"]["name"]
        })