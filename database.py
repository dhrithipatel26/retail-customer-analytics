
import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Establish a connection with the retail database
load_dotenv()
client = MongoClient(os.environ["MONGO_URI"])
retail_sales = client["retail_analytics"]["transactions"]


# Calculate overall retail performance
def sales_overview():
    pipeline = [
        {"$group": {
            "_id": None,
            "total_revenue": {"$sum": "$total_amount"},
            "total_transactions": {"$sum": 1},
            "units_sold": {"$sum": "$quantity"},
            "average_purchase": {"$avg": "$total_amount"}
        }}
    ]
    return list(retail_sales.aggregate(pipeline))


# Compare revenue across product categories
def category_performance():
    pipeline = [
        {"$group": {
            "_id": "$product_category",
            "revenue": {"$sum": "$total_amount"},
            "units_sold": {"$sum": "$quantity"}
        }},
        {"$sort": {"revenue": -1}}
    ]
    return list(retail_sales.aggregate(pipeline))


# Explore customer purchasing patterns by gender
def customer_patterns():
    pipeline = [
        {"$group": {
            "_id": "$gender",
            "total_spending": {"$sum": "$total_amount"},
            "average_spending": {"$avg": "$total_amount"},
            "transactions": {"$sum": 1}
        }}
    ]
    return list(retail_sales.aggregate(pipeline))


# Examine changes in monthly sales revenue
def monthly_performance():
    pipeline = [
        {"$group": {
            "_id": {
                "$dateToString": {
                    "format": "%Y-%m",
                    "date": "$date"
                }
            },
            "revenue": {"$sum": "$total_amount"}
        }},
        {"$sort": {"_id": 1}}
    ]
    return list(retail_sales.aggregate(pipeline))


# Test the database queries independently
if __name__ == "__main__":
    print("Overall Sales:", sales_overview())
    print("Category Performance:", category_performance())
    print("Customer Patterns:", customer_patterns())
    print("Monthly Performance:", monthly_performance())
