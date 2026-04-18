# 🧠 Employee Performance Prediction System 

---

## 📌 Overview
The **Employee Performance prediction System** is an AI-powered HR analytics platform designed to evaluate employee performance, predict future growth potential, and generate actionable workforce insights.

The system simulates real-world HR intelligence tools used in enterprises to support data-driven decisions such as promotions, training recommendations, risk analysis, and performance tracking.

---

## 🚀 Key Features

📊 Employee performance analytics dashboard  
🧠 AI-based performance scoring system  
🔮 Future performance prediction engine  
⚠ Risk level classification (Low / Medium / High)  
📈 Role-wise performance distribution analysis  
👤 Individual employee intelligence view  
📊 Interactive Streamlit dashboard  
⚡ Real-time filtering by role and employee ID  
🧠 Rule-based AI decision engine for HR insights  

---

## 🔄 System Workflow

Data Generation → Feature Engineering → Performance Scoring → Model Training → AI Rule Engine → Insights Generation → Streamlit Dashboard

### Step-by-step:
1. Generate synthetic employee dataset  
2. Clean and preprocess data  
3. Create performance score using weighted features  
4. Train ML model for performance estimation  
5. Apply AI engine for decision insights  
6. Generate predictions & recommendations  
7. Visualize results in Streamlit dashboard  

---

## 🧠 Tech Stack

| Category | Tools Used |
|----------|-----------|
| Programming | Python |
| Data Handling | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Visualization | Plotly |
| Dashboard | Streamlit |
| Version Control | Git & GitHub |

---

## 🤖 Model & Intelligence Details

### 🔹 Techniques Used:
- Synthetic Data Generation
- Feature Engineering (Performance Scoring)
- Random Forest Regression Model
- Rule-based AI Decision Engine
- Performance Segmentation

### 🔹 Input Features:
- Attendance
- Projects Completed
- Skills Score
- Feedback Score
- Experience

### 🔹 Output:
- Performance Score (0–100)
- Future Prediction Category
- Risk Level
- HR Recommendation

---

## 📊 Outputs

### ✔ Insights Generated:
- Employee performance score distribution  
- High vs medium vs low performers  
- Role-wise performance comparison  
- AI-based promotion prediction  
- Risk analysis for employees  
- Training recommendations  

---

### ✔ Dashboard Views:
📊 Performance Distribution Chart  
👤 Employee Intelligence Panel  
📈 Role-based Filtering View  
🧠 AI Insight Engine Output  
📊 KPI Metrics (Avg Score, High Performers, Employees)  

---

## 🖥️ Demo

### ▶ Run the Streamlit Dashboard:
```bash
streamlit run app.py
```

### 🌐 Open in Browser:
```
http://localhost:8501
```

---
## 📸 Dashboard Screenshots

### 🧠 Dashboard
![Dashboard](images/dashboard.png)


## ⚠️ Important Notes

📁 Project structure must remain intact  
📦 Install dependencies before running:

```bash
pip install -r requirements.txt
```

🚫 Do NOT run Streamlit using:
```bash
python app.py ❌
```

✔ Always use:
```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
Employee-Performance-Predictor/
│
├── app.py
├── ml_models.py
├── engine.py
├── requirements.txt
│
├── data/
│   └── employees.csv
│
├── src/
│   ├── data_gen.py
│   ├── preprocess.py
│   ├── train.py
│   ├── predict.py
│   ├── predict_single.py
│   └── visualize.py
│
├── outputs/
└── images/
```

---

## ▶️ How to Run

### Step 1: Clone Repository
```bash
git clone https://github.com/YOUR_USERNAME/employee-performance-predictor.git
cd employee-performance-predictor
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

### Step 3: Activate Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Run Streamlit App
```bash
streamlit run app.py
```

---

## 🎯 Conclusion

This project demonstrates how AI and machine learning can be applied to HR analytics for employee evaluation, performance prediction, and decision support systems.

It provides hands-on experience in:
- Data generation & preprocessing  
- Machine learning model training  
- AI-based decision systems  
- Business intelligence dashboards  
- Streamlit application development  

---

## 👨‍💻 Author
Yusra Sheikh Ashfaq