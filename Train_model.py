
import re

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

# ---------- 1. Load ----------
df = pd.read_csv("laptop_price.csv", encoding="cp1252")
print("Rows, columns:", df.shape)

# ---------- 2. Clean the messy text columns ----------
df["Ram"] = df["Ram"].str.replace("GB", "", regex=False).astype(int)
df["Weight"] = df["Weight"].str.replace("kg", "", regex=False).astype(float)

# Screen resolution -> touchscreen, IPS, pixels per inch
df["Touchscreen"] = df["ScreenResolution"].str.contains("Touchscreen").astype(int)
df["IPS"] = df["ScreenResolution"].str.contains("IPS").astype(int)
res = df["ScreenResolution"].str.extract(r"(\d{3,4})x(\d{3,4})").astype(int)
df["ppi"] = (((res[0] ** 2 + res[1] ** 2) ** 0.5) / df["Inches"]).round(2)


# CPU -> brand family
def cpu_brand(cpu: str) -> str:
    for name in ("Intel Core i7", "Intel Core i5", "Intel Core i3"):
        if cpu.startswith(name):
            return name
    if cpu.startswith("Intel"):
        return "Other Intel"
    if cpu.startswith("AMD"):
        return "AMD"
    return "Other"


df["Cpu_brand"] = df["Cpu"].apply(cpu_brand)


# Memory -> total GB of HDD and SSD (SSD includes Flash Storage)
def to_gb(text: str) -> float:
    num = float(re.search(r"[\d.]+", text).group())
    return num * 1024 if "TB" in text else num


def split_memory(mem: str):
    hdd, ssd = 0.0, 0.0
    for part in mem.split("+"):
        part = part.strip()
        if "HDD" in part or "Hybrid" in part:
            hdd += to_gb(part)
        else:  # SSD / Flash Storage
            ssd += to_gb(part)
    return hdd, ssd


df[["HDD", "SSD"]] = df["Memory"].apply(lambda m: pd.Series(split_memory(m)))

# GPU -> brand
df["Gpu_brand"] = df["Gpu"].str.split().str[0]


# OS -> simple groups
def os_group(os_name: str) -> str:
    if "Windows" in os_name:
        return "Windows"
    if os_name in ("macOS", "Mac OS X"):
        return "Mac"
    return "Linux / No OS / Other"


df["OS"] = df["OpSys"].apply(os_group)

# ---------- 3. Features and target ----------
cat_cols = ["Company", "TypeName", "Cpu_brand", "Gpu_brand", "OS"]
num_cols = ["Ram", "Weight", "Touchscreen", "IPS", "ppi", "HDD", "SSD"]
X = df[cat_cols + num_cols]
y = np.log(df["Price_euros"])  # log price = more stable predictions

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.15, random_state=2
)

# ---------- 4. Model pipeline ----------
pre = ColumnTransformer(
    [("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols)],
    remainder="passthrough",
)
model = Pipeline(
    [
        ("prep", pre),
        ("rf", RandomForestRegressor(n_estimators=300, random_state=3, n_jobs=-1)),
    ]
)
model.fit(X_train, y_train)

# ---------- 5. Evaluate ----------
pred = model.predict(X_test)
r2 = r2_score(y_test, pred)
mae = mean_absolute_error(np.exp(y_test), np.exp(pred))
print(f"R2 score : {r2:.3f}")
print(f"MAE (EUR): {mae:.1f}")

# ---------- 6. Save everything the app needs ----------
joblib.dump(
    {
        "model": model,
        "r2": r2,
        "mae": mae,
        "options": {c: sorted(df[c].unique().tolist()) for c in cat_cols},
        "rows": len(df),
    },
    "model.pkl",
)
print("Saved model.pkl  -> now run:  streamlit run app.py")