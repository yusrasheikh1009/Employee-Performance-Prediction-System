import pandas as pd

def predict_employee(model, row):
    df = pd.DataFrame([row])
    return model.predict(df)[0]