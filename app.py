import streamlit as st

from src.data_gen import generate_employees
from src.preprocess import create_features
from src.visualize import plot_distribution
from ml_models import load_model
from engine import EmployeeAIEngine

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Employee Performance Prediction System",
    layout="wide"
)

# ---------------- TITLE ----------------
st.title("🧠 Employee Performance Prediction System")
st.markdown("AI-powered system to predict employee performance and generate HR insights.")

# ---------------- DATA PIPELINE ----------------
df = generate_employees()
df = create_features(df)

model = load_model(df)
engine = EmployeeAIEngine()

# ---------------- KPIs ----------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Employees", len(df))
col2.metric("Average Prediction Score", round(df["score"].mean(), 2))
col3.metric("High Performers", len(df[df["score"] > 75]))

st.markdown("---")

# ---------------- FILTER SECTION ----------------
role = st.selectbox("Select Role", df["role"].unique())
filtered_df = df[df["role"] == role]

st.subheader("📊 Prediction Distribution by Role")
st.plotly_chart(plot_distribution(filtered_df), use_container_width=True)

# ---------------- EMPLOYEE PREDICTION VIEW ----------------
st.markdown("## 👤 Employee Performance Prediction View")

emp_id = st.slider("Select Employee ID", 1, len(df), 1)

emp = df.iloc[emp_id - 1]
score = emp["score"]

st.write(f"**Name:** {emp['name']}")
st.write(f"**Role:** {emp['role']}")
st.write(f"**Experience:** {emp['experience']} years")
st.write(f"**Predicted Performance Score:** {round(score, 2)}")

# ---------------- PREDICTION INSIGHTS ----------------
st.markdown("### 🔮 Prediction Insights")

st.success(engine.predict_future(score, emp["experience"]))
st.info(f"Risk Level: {engine.risk_level(score)}")
st.warning(f"Recommendation: {engine.recommendation(score)}")