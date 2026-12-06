import numpy as np
import pandas as pd

np.random.seed(42)

df = pd.DataFrame({
    "age": np.random.randint(18, 85, size=1000),
    "wheight": np.random.randint(50, 100, size=1000)
    "fvc": np.random.randint(2000, 5000, size=1000),
    "disease_duration": np.random.randint(1, 20, size=1000),
    "dysphagia": np.random.randint(0, 2, size=1000),
    "alsft_score": np.random.randint(0, 48, size=1000),
    "height": np.random.randint(150, 200, size=1000),
    "bmi": "wheight" / ("height" / 100) ** 2,

})

risk_score = (
    (df["fvc"] < 3000).astype(int) +
    (df["alsft_score"] < 30).astype(int) +
    (df["disease_duration"] > 10).astype(int) +
    (df["dysphagia"] == 1).astype(int)
)

df["risk_score"] = (risk_score >= 2).astype(int)