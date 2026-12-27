<div align="center">
 
# 🚗 Car Price Predictor
 
**Estimate the price of new and used cars with machine learning, to be served through a lightweight FastAPI service.**
 
![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-4169E1?logo=postgresql&logoColor=white)
![Status](https://img.shields.io/badge/status-in%20development-yellow)
 
[Status](#-status) · [Architecture](#-architecture) · [Getting started](#-getting-started) · [Results](#-model-performance) · [API](#-api-planned) · [Roadmap](#-roadmap)
 
</div>
 
---
 
## 📌 Overview
 
The goal is to send a car's details and get back an estimated price with a low and high range. New and used cars have separate models because their data differs.
 
This is a learning project covering the full path from raw data to a working API.
 
## 🚦 Status
 
Data cleaning, model training and model saving are **done**. The database, API and tests are **not built yet**.
 
## 🏗 Architecture
 
```mermaid
flowchart LR
    subgraph Training["Offline: training"]
        A[Kaggle CSVs] --> B[Clean] --> C[Train and compare] --> D[(Model files)]
    end
    subgraph Serving["Online: serving (planned)"]
        E[Client] --> F[FastAPI] --> G[Prediction service]
        F --> H[(PostgreSQL)]
    end
    D --> G
```
 
## 🧰 Tech stack
 
| Layer | Technology |
|---|---|
| Data and ML | pandas, NumPy, scikit-learn, joblib |
| API (planned) | FastAPI, Uvicorn, Pydantic |
| Storage (planned) | PostgreSQL, SQLAlchemy |
| Testing (planned) | pytest |
| Infrastructure | Docker Compose (database only) |
 
## 📁 Project structure
 
```text
Car_price_predictor/
├── app/                 API, validation, database access (planned)
├── ml/
│   ├── config.py        Paths, columns and rules
│   ├── cleaning.py      Cleaning for both datasets
│   ├── pipeline.py      Preparation and model pipeline
│   └── train.py         Compare, evaluate and save
├── tests/               Automated tests (planned)
├── data/                Raw CSVs (not committed)
├── models/              Trained models (not committed)
└── requirements.txt
```
 
## 🚀 Getting started
 
**Prerequisites:** Python 3.12+ and Git. Docker Desktop will be needed for the database.
 
### 1. Install
 
Clone the repository, open its folder, then run (Windows PowerShell):
 
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
 
### 2. Add the data
 
| Save as | Kaggle dataset |
|---|---|
| `data/cars_data_clean.csv` | `sukritchatterjee/used-cars-dataset-cardekho` |
| `data/cars_ds_final.csv` | `shreyrmishra/car-dataset` |
 
### 3. Train
 
```powershell
python -m ml.train
```
 
This saves a model file and an information file for each car type in `models/`.
 
## 🔢 Model inputs
 
| Car type | Inputs |
|---|---|
| Used | make, model, year, km, body type, fuel type, transmission, owner type, city |
| New | make, body type, fuel type, engine size (cc), seats |
 
The used-car model converts `year` into vehicle age, measured from 2023.
 
## 🧹 Data cleaning
 
- **Used cars** (37,805 rows): removed cars with 10 lakh km or more, cars older than 1990 and one impossible price above ₹10 crore.
- **New cars** (1,253 rows): removed duplicates and electric cars, recovered missing makes and fixed brand names.
- Missing values and rare categories are handled inside the training pipeline, so they are learned from training rows only.
 
## 📊 Model performance
 
Ridge, Random Forest and Histogram Gradient Boosting were compared with 5-fold cross-validation. Random Forest won for both.
 
| Model | Median-guess MAE | Cross-validation MAE | Test MAE | Test RMSE | Test R² |
|---|---|---|---|---|---|
| Used cars | ₹4,66,214 | ₹1,06,354 | ₹1,29,715 | ₹12,54,631 | 0.353 |
| New cars | ₹38,91,930 | ₹11,01,977 | ₹11,84,134 | ₹47,42,955 | 0.903 |
 
Adding `make` and `model` cut the used-car cross-validation MAE from ₹2,48,381 (best model without them) to ₹1,06,354.
 
## 🔌 API (planned)
 
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/predictions/used` | Estimate a used car's price |
| `POST` | `/predictions/new` | Estimate a new car's price |
| `GET` | `/predictions` | List history (`page`, `size`, `condition`) |
| `GET` | `/predictions/{id}` | View one prediction |
| `DELETE` | `/predictions/{id}` | Delete a prediction |
| `GET` | `/models/info` | Model metrics and allowed values |
| `GET` | `/health` | Service status |
 
## ⚠️ Limitations
 
- Prices come from old datasets, not live market quotes. New-car prices are ex-showroom.
- Used-car estimates are unreliable for rare and luxury cars.
- A range of price ± MAE will be very wide for cheap cars.
- Variants of one new car can fall in both training and test rows, so the new-car score may be optimistic.
- Electric new cars are not supported.
 
## 🗺 Roadmap
 
- [x] Data cleaning
- [x] Model training and evaluation
- [ ] Database
- [ ] Prediction API and history
- [ ] Tests
- [ ] On-road price estimate
- [ ] Web interface
- [ ] Containerize the application
 
## 👤 Author
 
**Arav Kacherikar** · B.Tech Computer Science, VIT Bhopal