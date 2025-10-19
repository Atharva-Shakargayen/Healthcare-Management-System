from fastapi import FastAPI
from backend.models.patient import Patient
from backend.db import mongo_client, redis_client, neo4j_client

app = FastAPI(title="Healthcare Record Management System")

@app.get("/patients")
def list_patients():
    return mongo_client.get_patients()

@app.post("/add_patient")
def add_patient(patient: Patient):
    new_patient = patient.dict()
    mongo_client.add_patient(new_patient)
    
    # Cache in Redis
    redis_client.cache_patient(new_patient["name"], new_patient)
    
    # Create relation in Neo4j
    neo4j_client.create_relation(new_patient["name"], "Dr. Default")
    
    return {"message": "Patient added successfully", "patient": new_patient}

@app.get("/relations")
def list_relations():
    return neo4j_client.get_relations()

@app.get("/cache/{patient_name}")
def get_cache(patient_name: str):
    cached = redis_client.get_cached_patient(patient_name)
    if cached:
        return {"cached_patient": cached}
    return {"message": "No cached data found"}
