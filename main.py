# main.py
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import joblib
import os
from fastapi.responses import StreamingResponse
import io

app = FastAPI()

# --- CORS Middleware for frontend access ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # allow all frontends
    allow_methods=["*"],      # GET, POST, etc.
    allow_headers=["*"]
)

# --- Load models ---
model_folder = "models"
rf_co2 = joblib.load(os.path.join(model_folder, "model_co2.pkl"))
rf_so2 = joblib.load(os.path.join(model_folder, "model_so2.pkl"))
rf_no2 = joblib.load(os.path.join(model_folder, "model_no2.pkl"))

# --- Industry Solutions ---
industry_solutions = {
    'steel': 'Focus on energy-efficient furnaces and CCUS.',
    'cement': 'Use supplementary cementitious materials.',
    'textiles': 'Install heat recovery and rooftop solar.',
    'default': 'Conduct audits and improve operational efficiency.'
}

# --- Prediction Endpoint ---
@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # Read CSV
    df = pd.read_csv(file.file)

    # Preprocess same as training
    df["Coal_Type"] = df["Coal_Type"].astype("category").cat.codes
    df["FGD"] = df["FGD"].map({"Yes":1, "No":0})
    df["ESP"] = df["ESP"].map({"Yes":1, "No":0})

    X = df[['Efficiency_%','Capacity_MW','SHR_kcal/kWh','Coal_Type','FGD','ESP']]

    # Predictions
    co2_pred = rf_co2.predict(X).tolist()
    so2_pred = rf_so2.predict(X).tolist()
    no2_pred = rf_no2.predict(X).tolist()

    # Attach industry solutions
    df['Solution'] = df['Plant_Name'].apply(lambda x: industry_solutions.get(x.lower(), industry_solutions['default']))

    # Return proper JSON
    response = {
        "predictions": {
            "CO2": co2_pred,
            "SO2": so2_pred,
            "NO2": no2_pred
        },
        "solutions": df['Solution'].tolist()
    }

    return response

# --- CSV Download Endpoint ---
@app.post("/download_csv")
async def download_csv(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)

    df["Coal_Type"] = df["Coal_Type"].astype("category").cat.codes
    df["FGD"] = df["FGD"].map({"Yes":1, "No":0})
    df["ESP"] = df["ESP"].map({"Yes":1, "No":0})

    X = df[['Efficiency_%','Capacity_MW','SHR_kcal/kWh','Coal_Type','FGD','ESP']]
    df['Pred_CO2'] = rf_co2.predict(X)
    df['Pred_SO2'] = rf_so2.predict(X)
    df['Pred_NO2'] = rf_no2.predict(X)
    df['Solution'] = df['Plant_Name'].apply(lambda x: industry_solutions.get(x.lower(), industry_solutions['default']))

    output = io.StringIO()
    df.to_csv(output, index=False)
    output.seek(0)

    return StreamingResponse(output, media_type="text/csv", headers={"Content-Disposition": "attachment; filename=carbon_report.csv"})
