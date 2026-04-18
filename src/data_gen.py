import pandas as pd
import numpy as np

def generate_employees(n=1000):
    np.random.seed(42)

    df = pd.DataFrame({
        "employee_id": range(1, n + 1),
        "name": [f"Emp_{i}" for i in range(n)],
        "role": np.random.choice(["Developer", "Analyst", "Manager", "Sales", "HR"], n),
        "experience": np.random.randint(0, 10, n),
        "attendance": np.random.randint(50, 100, n),
        "projects": np.random.randint(1, 20, n),
        "skills": np.random.randint(1, 100, n),
        "feedback": np.random.randint(1, 10, n)
    })

    return df