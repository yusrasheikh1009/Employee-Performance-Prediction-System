# ml_models.py

from src.train import train_model

def load_model(df):
    """
    Trains and returns model
    """
    model = train_model(df)
    return model