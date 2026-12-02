
# Transaction Fraud Detection System

An end-to-end Machine Learning project that identifies potentially fraudulent financial transactions using a Random Forest classification model. The project includes a **FastAPI backend** for fraud prediction and a **Streamlit frontend** for user interaction.

## Project Overview

Financial fraud detection is challenging because fraudulent transactions represent a very small proportion of all transactions. This project uses machine learning to identify suspicious transactions while handling severe class imbalance.

## Live Demo

🚀 **Try the application here:** [Transaction Fraud Detection App](https://transaction-fraud-detection-git-t5jdqrcpsrpgzbg4hxacrn.streamlit.app/)

### Objectives

- Analyze financial transaction data.
- Identify patterns associated with fraudulent transactions.
- Handle imbalanced classification data.
- Train and evaluate machine learning models.
- Build a REST API using FastAPI.
- Create an interactive interface using Streamlit.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Testing | Swagger UI |
| Version Control | Git, GitHub |

## Dataset

The project uses a synthetic financial transaction dataset based on the PaySim dataset.

- Total transactions: 6,362,620
- Fraudulent transactions: 8,213
- Non-fraudulent transactions: 6,354,407
- Fraud percentage: Approximately 0.13%

The dataset is highly imbalanced, making fraud detection a challenging classification problem.

## Project Workflow

1. Data loading and exploration
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature engineering
5. Handling class imbalance
6. Model training
7. Model evaluation
8. FastAPI development
9. Streamlit frontend development

## Feature Engineering

The following features were used to improve model performance:

- `hour_of_day`
- `time_period`
- `hour_sin`
- `hour_cos`

The final model uses the following features:

- `step`
- `type`
- `amount`
- `oldbalanceOrg`
- `oldbalanceDest`
- `hour_of_day`
- `time_period`
- `hour_sin`
- `hour_cos`

## Machine Learning Models

The following models were evaluated:

- Logistic Regression
- Random Forest Classifier

### Best Model: Random Forest Classifier

The final Random Forest model was configured with:

- `n_estimators=50`
- `max_depth=15`
- `min_samples_leaf=5`
- `class_weight="balanced"`

Class weighting was used to give greater importance to the minority fraud class.

## Model Evaluation

Accuracy alone is not sufficient for evaluating an imbalanced classification problem. Therefore, Precision, Recall, F1-score, and Precision-Recall AUC were considered.

| Metric | Validation Result |
|---|---:|
| PR-AUC | 0.8117 |
| Precision (Threshold 0.4) | 0.835 |
| Recall (Threshold 0.4) | 0.757 |
| F1-score (Threshold 0.4) | 0.794 |

**Test Set Results**

| Metric | Result |
|---|---:|
| Accuracy | 99.9366% |
| PR-AUC | 0.7815 |

The classification threshold was adjusted to balance fraud detection and false alarms.

## Application Architecture

```text
                User
                  |
                  v
          Streamlit Frontend
                  |
                  v
             FastAPI
                  |
                  v
        Data Preprocessing
                  |
                  v
       Random Forest Model
                  |
                  v
       Fraud Prediction Result
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/health` | Health check |
| POST | `/predict` | Predict transaction fraud |

### API Documentation

After starting the backend, open:

```text
http://127.0.0.1:8000/docs
```

## Project Structure

```text
Transaction-Fraud-Detection/
│
├── backend/
│   ├── app/
│   │   ├── model.py
│   │   ├── schemas.py
│   │   └── utils.py
│   │
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
├── README.md
└── .gitignore
```

Adjust this structure if your actual folders or filenames differ.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Navjot1805/Transaction-Fraud-Detection-.git
cd Transaction-Fraud-Detection-
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 4. Run FastAPI

From the `backend` directory:

```bash
python -m uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

### 5. Run Streamlit Frontend

Open another terminal and navigate to the project root:

```bash
cd frontend
```

Install frontend dependencies:

```bash
pip install -r requirements.txt
```

Start Streamlit:

```bash
python -m streamlit run app.py
```

The frontend will open at:

```text
http://localhost:8501
```

## Future Improvements

- Deploy the application to cloud platforms.
- Integrate real-time transaction monitoring.
- Experiment with advanced anomaly detection techniques.
- Improve model explainability using SHAP.
- Add transaction history and fraud analytics dashboards.

## Author

**Navjot Kaur**

B.Tech Computer Science and Engineering

GitHub: [Navjot1805](https://github.com/Navjot1805)
