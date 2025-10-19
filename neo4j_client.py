from neo4j import GraphDatabase
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

uri = os.getenv("NEO4J_URI")
user = os.getenv("NEO4J_USER")
password = os.getenv("NEO4J_PASSWORD")

driver = GraphDatabase.driver(uri, auth=(user, password))

def create_relation(patient_name, doctor_name):
    with driver.session() as session:
        session.run(
            "MERGE (p:Patient {name:$patient}) "
            "MERGE (d:Doctor {name:$doctor}) "
            "MERGE (p)-[:VISITS]->(d)",
            patient=patient_name, doctor=doctor_name
        )

def get_relations():
    with driver.session() as session:
        result = session.run("MATCH (p:Patient)-[r:VISITS]->(d:Doctor) RETURN p.name, d.name")
        return [{"from": record["p.name"], "to": record["d.name"]} for record in result]
