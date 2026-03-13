import hashlib
import json
from datetime import datetime
import random

def generate_digital_signature(patient_id, diagnosis, treatment_history, timestamp):
    """
    Simulates a digital signature using SHA-256 hashing of the record contents.
    In a real blockchain, this would be signed with a private key.
    """
    record_string = f"{patient_id}{diagnosis}{treatment_history}{timestamp}"
    return hashlib.sha256(record_string.encode()).hexdigest()

def create_medical_record(patient_id, diagnosis, treatment):
    """
    Creates a synthetic medical record with the required blockchain variables.
    """
    timestamp = datetime.now().isoformat()
    signature = generate_digital_signature(patient_id, diagnosis, treatment, timestamp)
    
    return {
        "patient_id": patient_id,
        "diagnosis": diagnosis,
        "treatment_history": treatment,
        "timestamp": timestamp,
        "digital_signature": signature
    }

def simulate_records(count=5):
    diagnoses = ["Hypertension", "Type 2 Diabetes", "Asthma", "Migraine", "Acute Bronchitis"]
    treatments = [
        "Prescribed Amlodipine 5mg daily",
        "Recommended lifestyle changes and Metformin",
        "Inhaler prescribed (Salbutamol)",
        "Rest and Ibuprofen 400mg",
        "Amoxicillin course for 7 days"
    ]
    
    records = []
    for i in range(count):
        p_id = f"PAT-{random.randint(1000, 9999)}"
        diag = random.choice(diagnoses)
        treat = random.choice(treatments)
        records.append(create_medical_record(p_id, diag, treat))
    
    return records

if __name__ == "__main__":
    print("--- Simulating Blockchain-Based Medical Records ---")
    simulated_data = simulate_records(3)
    
    # Print the simulated records in a clean JSON format
    for i, record in enumerate(simulated_data, 1):
        print(f"\nRecord {i}:")
        print(json.dumps(record, indent=4))
        
    # Demonstration of Tamper-Proofing (Integrity Check)
    print("\n--- Integrity Check Demonstration ---")
    test_record = simulated_data[0]
    original_signature = test_record["digital_signature"]
    
    print(f"Original Signature for {test_record['patient_id']}: {original_signature[:16]}...")
    
    # Tamper with the record
    print("Simulating data tampering: Changing diagnosis...")
    test_record["diagnosis"] = "Healthy"
    
    new_signature = generate_digital_signature(
        test_record["patient_id"], 
        test_record["diagnosis"], 
        test_record["treatment_history"], 
        test_record["timestamp"]
    )
    
    print(f"New Signature: {new_signature[:16]}...")
    
    if original_signature != new_signature:
        print("ALERT: INTEGRITY BREACH DETECTED! Signature mismatch.")
    else:
        print("Data is intact.")
