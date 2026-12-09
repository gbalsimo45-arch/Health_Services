# Barangay Health Service Analytics Dashboard

A Streamlit demonstration dashboard for exploring barangay health service utilization, patient visit patterns, age-group distribution, and management insights.

## Project structure

```text
Health_Services/
├── data/
│   └── sample_barangay_health_services_500.csv
├── app.py
├── train_model.py
├── requirements.txt
└── README.md
```

## Important data notice

The included 500-row CSV is **synthetic sample data** created for development and demonstration. It is not real patient or barangay health-center data. Obtain authorization, remove direct identifiers, and use appropriately anonymized records before research or operational use.

## Run locally in VS Code

Open a terminal in this `Health_Services` folder.

### 1. Create and activate a virtual environment (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this in the same terminal and try activation again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 2. Install packages

```powershell
py -m pip install -r requirements.txt
```

### 3. Train the demonstration demand model (optional)

```powershell
py train_model.py
```

This prints MAE, RMSE, and R² for a chronological holdout and creates `health_demand_model.joblib`. The current dashboard displays descriptive insights; the trained model is a separate demonstration artifact and is not yet used to generate a forecast in the dashboard.

### 4. Start Streamlit

```powershell
py -m streamlit run app.py
```

Streamlit will show a local URL, usually `http://localhost:8501`.

## Dashboard sections

1. Overview: visit records, service types, barangays, visit trends, service utilization.
2. Dataset Exploration: preview, descriptive statistics, missing-value analysis.
3. Patient Visit Trends: daily visits and service distribution.
4. Age Group Distribution: health service users by age group.
5. Management Insights: descriptive resource-planning prompts and CSV export.

## Deploy to Streamlit Community Cloud

1. Create a GitHub repository and upload the contents of this `Health_Services` folder.
2. Ensure `app.py`, `requirements.txt`, and the `data` folder are in the repository root.
3. Open Streamlit Community Cloud and sign in with GitHub.
4. Choose **Create app**, select the repository, branch, and `app.py` as the main file path.
5. Deploy the app.

Do not upload identifiable patient information or secrets to a public GitHub repository.
