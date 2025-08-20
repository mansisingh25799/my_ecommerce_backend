import json
from my_ecommerce_backend.database import collection
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(BASE_DIR, "products.json")

with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

if isinstance(data, dict):
    data = [data]  # Ensure it's a list of dicts

if data:
    collection.insert_many(data)
    print(f"✅ Inserted {len(data)} products into MongoDB")
else:
    print("⚠️ No data found in the file")
