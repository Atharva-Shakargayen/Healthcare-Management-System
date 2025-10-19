from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB = os.getenv("MONGO_DB")

client = MongoClient(MONGO_URI)
db = client[MONGO_DB]
patients_collection = db["patients"]

def get_patients():
    return list(patients_collection.find({}, {"_id": 0}))

def add_patient(patient_data):
    patients_collection.insert_one(patient_data)
    return patient_data
