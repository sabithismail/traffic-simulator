"""
Trains a Random Forest model to predict road speed (and therefore
congestion level) from time-of-day patterns, using a public traffic
dataset such as METR-LA or PEMS-BAY.

EXPECTED INPUT (backend/data/traffic.csv), long format:
    timestamp,sensor_id,speed
    2012-03-01 00:00:00,773869,64.4
    2012-03-01 00:05:00,773869,62.1
    ...

Where to get this data:
  - METR-LA and PEMS-BAY (the two standard traffic-forecasting benchmarks)
    are distributed as .h5 files by the DCRNN paper's repo:
    https://github.com/liyaguang/DCRNN
  - Convert the .h5 to the long-format CSV above with pandas:
        import pandas as pd
        df = pd.read_hdf("metr-la.h5")          # wide format: time x sensors
        long_df = df.reset_index().melt(
            id_vars="index", var_name="sensor_id", value_name="speed"
        ).rename(columns={"index": "timestamp"})
        long_df.to_csv("data/traffic.csv", index=False)

Run with:  python -m app.model.train   (from the backend/ directory)
"""
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

DATA_PATH = "data/traffic.csv"
MODEL_PATH = "app/model/congestion_model.joblib"


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["hour"] = df["timestamp"].dt.hour
    df["day_of_week"] = df["timestamp"].dt.dayofweek

    df = df.sort_values(["sensor_id", "timestamp"])
    df["speed_lag1"] = df.groupby("sensor_id")["speed"].shift(1)
    df = df.dropna(subset=["speed_lag1"])
    return df


def main():
    df = pd.read_csv(DATA_PATH)
    df = build_features(df)

    features = ["hour", "day_of_week", "speed_lag1"]
    X = df[features]
    y = df["speed"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(n_estimators=150, max_depth=12, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    mae = mean_absolute_error(y_test, preds)
    print(f"Test MAE: {mae:.2f}  (lower is better, same units as 'speed' column)")

    joblib.dump(model, MODEL_PATH)
    print(f"Saved trained model to {MODEL_PATH}")


if __name__ == "__main__":
    main()
