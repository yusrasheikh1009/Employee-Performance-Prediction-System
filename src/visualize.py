import plotly.express as px

def plot_distribution(df):
    fig = px.histogram(df, x="score", color="role", title="Performance Distribution")
    return fig