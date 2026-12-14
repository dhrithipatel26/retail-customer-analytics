
import os
import pandas as pd
from pymongo import MongoClient, UpdateOne
from dotenv import load_dotenv

# Load the MongoDB connection details securely
load_dotenv()
client = MongoClient(os.environ["MONGO_URI"])

# Select the retail database and collection
retail_db = client["retail_analytics"]
sales_collection = retail_db["transactions"]

# Read the retail sales dataset from Kaggle
retail_records = pd.read_csv("retail_sales_dataset.csv")

# Clean column names for easier database queries
retail_records.columns = (
    retail_records.columns.str.lower().str.replace(" ", "_")
)

# Convert transaction dates into datetime format
retail_records["date"] = pd.to_datetime(retail_records["date"])

# Convert the dataset into MongoDB documents
sales_documents = retail_records.to_dict("records")

# Create a unique index to prevent duplicate transactions
sales_collection.create_index("transaction_id", unique=True)

# Import records without duplicating existing transactions
sales_collection.bulk_write([
    UpdateOne(
        {"transaction_id": record["transaction_id"]},
        {"$set": record},
        upsert=True
    )
    for record in sales_documents
])

print("Retail dataset imported successfully!")
print("Database:", retail_db.name)
print("Collection:", sales_collection.name)
print("Total transactions:", sales_collection.count_documents({}))

client.close()
