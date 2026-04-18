import numpy as np

def create_features(df):
    df = df.copy()

    df["score"] = (
        df["attendance"] * 0.25 +
        df["projects"] * 2 +
        df["skills"] * 0.3 +
        df["feedback"] * 3
    )

    df["score"] = (
        (df["score"] - df["score"].min()) /
        (df["score"].max() - df["score"].min())
    ) * 100

    return df