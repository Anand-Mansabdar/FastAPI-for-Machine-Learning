import io
import joblib 
import pandas as pd
from fastapi import FastAPI, HTTPException, File, UploadFile
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

app = FastAPI()

model = joblib.load("house_model.joblib")
features = joblib.load("house_features.joblib")


class HouseFeatures(BaseModel):
  MedInc: float = Field(gt=0, description="Median Income of Neighborhood")
  HouseAge: float = Field(gt=0, description="Average age of the house in the block")
  AveRooms: float = Field(gt=0, description="Average number of rooms")
  AveBedrms: float = Field(gt=0, description="Average number of bedrooms")
  Polulation: float = Field(gt=0, description="Average population")
  AveOccup: float = Field(gt=0, description="Average number of occupancy")
  Latitude: float = Field(gt=32, le=42, description="Latitude coordinates")
  Longitude: float = Field(gt=-125, le=-114, description="Longitude coordinates")
  

@app.get("/")
def home():
  return {
    "message": "California House Prediction API",
    "status": "running",
    "endpoint": "send POST request to /predict"
  }
  
@app.get("/health")
def health():
  return {
    "status": "running",
    "model": "Random Forest Regressor",
    "features": features,
    "average_error": "$32773.108008720934"
  }
  
@app.post("/predict")
def predict(house: HouseFeatures):
  try:
    input_data = pd.DataFrame([{
      "MedInc": house.MedInc,
      "HouseAge": house.HouseAge,
      "AveRooms": house.AveRooms,
      "AveBedrms": house.AveBedrms,
      "Population": house.Polulation,
      "AveOccup": house.AveOccup,
      "Latitude": house.Latitude,
      "Longitude": house.Longitude
    }])
    
    predicted = model.predict(input_data)[0]
    price_usd = predicted * 100000
    
    return {
      "predicted_price": f"${price_usd:, .0f}",
      "predicted_price_short" : f"${predicted:.2f} hundred thousand",
      "fidence_range": f"${price_usd - 32773:,.0f} to ${price_usd + 32773:,.0f}"
    }
  except Exception as e:
    raise HTTPException(
      status_code=400,
      detail= f"Prediction failed: {str(e)}"
    )
    
@app.post("/predict-file")
async def predict_file(file: UploadFile=File(...)):
  if not file.filename.endswith(".csv"):
    raise HTTPException(status_code=400, detail="Please upload a csv file only")
  
  contents = await file.read()
  df = pd.read_csv(
    io.BytesIO(contents),
    sep="\t",
    engine='python'
  )
  df.columns = [col.strip() for col in df.columns]
  
  required_columns = [
    'MedInc', 'HouseAge', 'AveRooms', 'AveBedrms',
    'Population', 'AveOccup', 'Latitude', 'Longitude'
  ]
  
  missing_columns = [
    col for col in required_columns
    if col not in df.columns
  ]
  
  if missing_columns:
    raise HTTPException(
      status_code=400, 
      detail=f"Missing required columns: {missing_columns}"
    )
    
  if len(df) == 0:
    raise HTTPException(
      status_code=400, 
      detail=f"No data in CSV file"
    )
  
  try:
    predictions = model.predict(df[required_columns])
    
    df["predicted_columns_usd"] = predictions
    
    df["predicted_columns_usd"] = df["predicted_columns_usd"].apply(lambda x: f"${x:,.0f}")
    
    output = df.to_csv(index=False)
    
    return StreamingResponse(
      io.StringIO(output),
      media_type="text/csv",
      headers={
        "Content-Disposition": "attachment; filename=predictions.csv"
      }
    )
  except Exception as e:
    raise HTTPException(status_code=500, detail=f"Server error: {e}")