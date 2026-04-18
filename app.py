import streamlit as st

from src.data_gen import generate_employees
from src.preprocess import create_features
from src.visualize import plot_distribution
from ml_models import load_model
from engine import EmployeeAIEngine

st.set_page_config(page_title="Employee Intelligence System", layout="wide")

# ---------------- UI STYLE ----------------
st.markdown("""
<style>
body {
    background-color: #0b0f1a;
    color: white;
}
h1 {
    color: #00f7ff;
}
.stMetric {
    background: linear-gradient(90deg,#111827,#0f172a);
    padding: 15px;
    border-radius: 10px;
    box-shadow: 0 0 12px #00f7ff33;
}
</style>
""", unsafe_allow_html=True)

st.title("🧠 Employee Intelligence System")

# ---------------- DATA PIPELINE ----------------
df = generate_employees()
df = create_features(df)

model = load_model(df)
engine = EmployeeAIEngine()

# ---------------- KPIs ----------------
col1, col2, col3 = st.columns(3)

col1.metric("Employees", len(df))
col2.metric("Avg Score", round(df["score"].mean(), 2))
col3.metric("High Performers", len(df[df["score"] > 75]))

st.markdown("---")

# ---------------- FILTER ----------------
role = st.selectbox("Select Role", df["role"].unique())
filtered = df[df["role"] == role]

st.plotly_chart(plot_distribution(filtered), use_container_width=True)

# ---------------- EMPLOYEE VIEW ----------------
st.markdown("## 👤 Employee Intelligence View")

emp_id = st.slider("Select Employee ID", 1, len(df), 1)

emp = df.iloc[emp_id - 1]
score = emp["score"]

st.write(f"**Name:** {emp['name']}")
st.write(f"**Role:** {emp['role']}")
st.write(f"**Experience:** {emp['experience']} years")
st.write(f"**Score:** {round(score,2)}")

st.markdown("### 🔮 AI Insights")

st.success(engine.predict_future(score, emp["experience"]))
st.info(engine.risk_level(score))
st.warning(engine.recommendation(score))