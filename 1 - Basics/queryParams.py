from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

all_customers = [
  {"id": 101, "name": "Anand", "city": "Hyderabad", "risk": "low"},
  {"id": 102, "name": "Raghav", "city": "Banglore", "risk": "medium"},
  {"id": 103, "name": "Virat", "city": "Delhi", "risk": "low"},
  {"id": 104, "name": "Rohit", "city": "Mumbai", "risk": "low"},
  {"id": 105, "name": "Bhuvi", "city": "Uttar Pradesh", "risk": "high"},
]

@app.get("/customers")
def get_customers(city: str, risk: str):
  filtered = [
    c for c in all_customers
      if c["city"] == city and c["risk"] == risk
  ]
  
  return {
    "city": city,
    "risk": risk,
    "count": len(filtered),
    "results": filtered
  }