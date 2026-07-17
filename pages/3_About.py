import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="📖",
    layout="wide"
)

st.title("📖 About Diabetes Predictor")

st.markdown("""
## 🩺 What is Diabetes?

Diabetes is a chronic medical condition that occurs when the body cannot effectively regulate blood sugar (glucose) levels. It can lead to serious health complications if left untreated.

---

## ⚠ Common Symptoms

- Frequent urination
- Increased thirst
- Increased hunger
- Fatigue
- Blurred vision
- Slow wound healing
- Unexplained weight loss

---

## 🍎 Prevention Tips

- Eat a healthy balanced diet
- Exercise regularly (30–45 minutes daily)
- Maintain a healthy body weight
- Reduce sugar intake
- Get regular health checkups
- Avoid smoking and excessive alcohol

---

## 📊 About This Project

**Diabetes Predictor** is a Machine Learning-based web application developed using:

- 🐍 Python
- 🎨 Streamlit
- 🤖 Scikit-Learn
- 📊 Plotly
- 📄 ReportLab

The application predicts diabetes risk using the **Pima Indians Diabetes Dataset**.

---

## ⚠ Disclaimer

This application is developed for educational purposes only.

It is **NOT** a replacement for professional medical advice. Please consult a qualified healthcare provider for diagnosis and treatment.
""")