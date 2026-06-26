from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
  return {
    "message": "FastAPI Server working"
  }
  

@app.get("/hi")
def greet():
  return {
    "message": "Good Morning...."
  }
  
# HTTP Methods 

@app.get("/customer")
def get_customer(customer_id: int, city: str):
  # http://localhost:8000/customer?customer_id=101&city=hyderabad
  return {
    "customer_id": customer_id,
    "name": "Anand Mansabdar",
    "city": city,
    "status": "active"
  }