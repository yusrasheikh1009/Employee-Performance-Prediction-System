import numpy as np
import pandas as pd

def generate_data(n=1000):
    np.random.seed(42)

    data = pd.DataFrame({
        "employee_id": range(1, n+1),
        "age": np.random.randint(22, 60, n),
        "department": np.random.choice(["IT", "HR", "Sales", "Finance"], n),
        "attendance": np.random.randint(50, 100, n),
        "training_hours": np.random.randint(0, 50, n),
        "projects_completed": np.random.randint(1, 20, n),
        "feedback_score": np.random.randint(1, 10, n)
    })

    # Performance score formula
    data["performance_score"] = (
        data["attendance"] * 0.3 +
        data["training_hours"] * 0.2 +
        data["projects_completed"] * 2 +
        data["feedback_score"] * 3
    )

    # Normalize to 0–100
    data["performance_score"] = (
        (data["performance_score"] - data["performance_score"].min()) /
        (data["performance_score"].max() - data["performance_score"].min())
    ) * 100

    # Labels
    def label(score):
        if score >= 75:
            return "High Performer"
        elif score >= 50:
            return "Medium Performer"
        return "Low Performer"

    data["label"] = data["performance_score"].apply(label)

    return data