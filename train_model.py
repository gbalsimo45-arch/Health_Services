import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import numpy as np

BASE = Path(__file__).parent
DATA = BASE / "data" / "sample_barangay_health_services_500.csv"
MODEL = BASE / "health_demand_model.joblib"

df = pd.read_csv(DATA, parse_dates=["Visit_Date"])
daily = df.groupby("Visit_Date").size().sort_index().asfreq("D", fill_value=0).rename("visits").to_frame()
daily["day_of_week"] = daily.index.dayofweek
daily["month"] = daily.index.month
daily["lag_1"] = daily["visits"].shift(1)
daily["lag_7"] = daily["visits"].shift(7)
daily = daily.dropna()

if len(daily) < 20:
    raise ValueError("Not enough daily records to train the demonstration model.")

X = daily[["day_of_week", "month", "lag_1", "lag_7"]]
y = daily["visits"]
split = int(len(daily) * 0.8)
X_train, X_test = X.iloc[:split], X.iloc[split:]
y_train, y_test = y.iloc[:split], y.iloc[split:]

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)
pred = model.predict(X_test)

print("Demonstration model evaluation (chronological 80/20 split)")
print(f"MAE:  {mean_absolute_error(y_test, pred):.3f}")
print(f"RMSE: {np.sqrt(mean_squared_error(y_test, pred)):.3f}")
print(f"R²:   {r2_score(y_test, pred):.3f}")
joblib.dump(model, MODEL)
print(f"Saved model to: {MODEL}")
