class EmployeeAIEngine:

    def predict_future(self, score, exp):
        if score >= 80 and exp > 4:
            return "🚀 Promotion Highly Likely"
        elif score >= 60:
            return "📈 Stable Performer"
        elif score >= 40:
            return "⚠ Needs Improvement"
        else:
            return "🔴 High Risk"

    def risk_level(self, score):
        if score >= 75:
            return "Low Risk"
        elif score >= 50:
            return "Medium Risk"
        return "High Risk"

    def recommendation(self, score):
        if score >= 80:
            return "Assign leadership role"
        elif score >= 60:
            return "Upskill recommended"
        return "Immediate training required"