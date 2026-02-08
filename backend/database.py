from pymongo import MongoClient
from datetime import datetime, timedelta
import random

# -------------------------------
# MongoDB Connection
# -------------------------------
client = MongoClient("mongodb://localhost:27017/")
db = client["green_area_db"]

# Collections
analysis_collection = db["analysis_results"]
# users_collection = db["users"]

# -------------------------------
# CNN RESULT STORAGE
# -------------------------------
def save_result(image_name, green_percentage, hazard_level, confidence):
    data = {
        "image_name": image_name,
        "green_percentage": float(green_percentage),
        "hazard_level": hazard_level,
        "confidence": float(confidence),
        "timestamp": datetime.now()
    }
    analysis_collection.insert_one(data)
    return True


