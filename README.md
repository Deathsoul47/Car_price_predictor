<div align="center">

# 🚗 Car Price Predictor

**Estimate the price of new and used cars with machine learning, served through a lightweight FastAPI service.**

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-4169E1?logo=postgresql&logoColor=white)
![Status](https://img.shields.io/badge/status-in%20development-yellow)

[Features](#-features) · [Architecture](#-architecture) · [Getting started](#-getting-started) · [API](#-api) · [Roadmap](#-roadmap)

</div>

---

## 📌 Overview

Send a car's details and get back an estimated price with a low and high range. New and used cars have separate models because their data differs. Each successful prediction is saved for later review.

This is a learning project covering the full path from raw data to a working API.

## ✨ Features

- Price estimates for **new** and **used** cars
- A low and high range based on the model's average error
- Comparison of Ridge, Random Forest and Histogram Gradient Boosting
- Input validation with clear error messages
- Prediction history with pagination and deletion

## 🏗 Architecture

```mermaid
flowchart LR
    subgraph Training["Offline: training"]
        A[Kaggle CSVs] --> B[Clean] --> C[Train and compare] --> D[(Model files)]
    end
    subgraph Serving["Online: serving"]
        E[Client] --> F[FastAPI] --> G[Prediction service]
        F --> H[(PostgreSQL)]
    end
    D --> G
```

## 🧰 Tech stack

| Layer | Technology |
|---|---|
| Data and ML | pandas, NumPy, scikit-learn, joblib |
| API | FastAPI, Uvicorn, Pydantic |
| Storage | PostgreSQL, SQLAlchemy |
| Testing | pytest |
| Infrastructure | Docker Compose (database only) |

## 📁 Project structure

```text
car-price-predictor/
├── app/                 API, validation, database access
├── ml/                  Cleaning and training
├── tests/               Automated tests
├── data/                Raw CSVs (not committed)
├── models/              Trained models (not committed)
├── docker-compose.yml   PostgreSQL service
├── requirements.txt
└── try_api.py           Sample client
```

## 🚀 Getting started

**Prerequisites:** Python 3.12+, Git and Docker Desktop.

### 1. Install

Clone the repository, open its folder, then run:

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Add the data

| Save as | Kaggle dataset |
|---|---|
| `data/used_cars.csv` | `sukritchatterjee/used-cars-dataset-cardekho` |
| `data/new_cars.csv` | `shreyrmishra/car-dataset` |

### 3. Train and run

```bash
python ml/train.py
docker compose up -d
uvicorn app.main:app --reload
```

Check the service at `http://127.0.0.1:8000/health`. In a second terminal, run `python try_api.py`.

## 🔌 API

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/predictions/used` | Estimate a used car's price |
| `POST` | `/predictions/new` | Estimate a new car's price |
| `GET` | `/predictions` | List history (`page`, `size`, `condition`) |
| `GET` | `/predictions/{id}` | View one prediction |
| `DELETE` | `/predictions/{id}` | Delete a prediction |
| `GET` | `/models/info` | Model metrics and allowed values |
| `GET` | `/health` | Service status |

## 📊 Model performance

| Model | Best algorithm | MAE (₹) | RMSE (₹) | R² |
|---|---|---|---|---|
| Used cars | _pending_ | _pending_ | _pending_ | _pending_ |
| New cars | _pending_ | _pending_ | _pending_ | _pending_ |

## 🧪 Tests

With the models trained and the database running:

```bash
python -m pytest
```

## ⚠️ Limitations

- Prices reflect historical datasets, not live market quotes.
- The price range is a rough guide, not a statistical guarantee.
- Intended for local use; there is no authentication.

## 🗺 Roadmap

- [ ] Data cleaning
- [ ] Model training and evaluation
- [ ] Prediction API and history
- [ ] Tests
- [ ] On-road price estimate
- [ ] Web interface
- [ ] Containerize the application

## 👤 Author

**Arav Kacherikar** · B.Tech Computer Science, VIT Bhopal