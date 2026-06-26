from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

risky_profiles = {
  101: {"name": "Anand", "risk": "low"},
  102: {"name": "Hardik", "risk": "medium"},
  103: {"name": "Atharva", "risk": "high"}
}

@app.get("/customer/{customer_id}")
def get_customer(customer_id: int):
  if customer_id not in risky_profiles:
    return {
      "message": f"error: No customer found with id: {customer_id}"
    }
  
  profile = risky_profiles[customer_id]
  
  return {
    "customer_id": customer_id,
    "name": profile["name"],
    "risk": profile["risk"]
  }