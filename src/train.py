from sklearn.ensemble import RandomForestRegressor

def train_model(df):
    X = df[["attendance", "projects", "skills", "feedback"]]
    y = df["score"]

    model = RandomForestRegressor(n_estimators=120, random_state=42)
    model.fit(X, y)

    return model