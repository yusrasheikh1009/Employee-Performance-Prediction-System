import pandas as pd
import numpy as np

def generate_hr_data(n=1000):
    return pd.DataFrame({
        "attendance": np.random.randint(50, 100, n),
        "training": np.random.randint(0, 50, n),
        "projects": np.random.randint(1, 20, n),
        "feedback": np.random.randint(1, 10, n),
    })


def generate_sales_data(n=1000):
    return pd.DataFrame({
        "leads": np.random.randint(10, 200, n),
        "conversion": np.random.randint(1, 100, n),
        "revenue": np.random.randint(1000, 50000, n),
        "calls": np.random.randint(20, 300, n),
    })


def generate_finance_data(n=1000):
    return pd.DataFrame({
        "expense": np.random.randint(1000, 100000, n),
        "income": np.random.randint(2000, 150000, n),
        "transactions": np.random.randint(10, 500, n),
        "risk_score": np.random.randint(1, 100, n),
    })


def generate_ops_data(n=1000):
    return pd.DataFrame({
        "delivery_time": np.random.randint(1, 10, n),
        "orders": np.random.randint(10, 500, n),
        "efficiency": np.random.randint(1, 100, n),
        "delays": np.random.randint(0, 50, n),
    })