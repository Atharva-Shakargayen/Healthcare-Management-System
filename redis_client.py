import redis
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

r = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=int(os.getenv("REDIS_PORT")),
    db=int(os.getenv("REDIS_DB")),
    decode_responses=True
)

def cache_patient(patient_id, patient_data):
    r.set(patient_id, str(patient_data))

def get_cached_patient(patient_id):
    data = r.get(patient_id)
    return data
