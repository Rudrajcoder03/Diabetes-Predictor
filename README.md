# 🩺 Diabetes Predictor

An AI-powered Diabetes Prediction System built using **Machine Learning** and **Streamlit**. This application predicts whether a patient is at risk of diabetes based on health parameters and provides interactive analytics, visualizations, and a downloadable medical report.

---

## 📌 Project Overview

Diabetes Predictor is a healthcare-focused machine learning web application that uses the **Pima Indians Diabetes Dataset** to predict diabetes risk. The application features a modern Streamlit interface, interactive charts, and PDF report generation.

---

## ✨ Features

- 🤖 AI-based Diabetes Prediction
- 📊 Interactive Analytics Dashboard
- 🍩 Risk Gauge Chart (Plotly)
- 📈 Prediction Probability Visualization
- 📄 Downloadable PDF Medical Report
- 💡 Personalized Health Recommendations
- 📋 Patient Health Summary
- 🎨 Modern Apple-inspired User Interface
- 📱 Responsive Multi-Page Dashboard

---

## 🛠 Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Machine Learning | Scikit-Learn |
| Frontend | Streamlit |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly |
| PDF Generation | ReportLab |
| Version Control | Git & GitHub |

---

## 📂 Project Structure

```text
DiabetesSenseAI/
│
├── app.py
├── diabetes.csv
├── diabetes_model.pkl
├── scaler.pkl
├── requirements.txt
├── README.md
├── style.css
│
├── pages/
│   ├── 1_Prediction.py
│   ├── 2_Analytics.py
│   ├── 3_About.py
│   └── 4_Developer.py
│
└── utils/
    ├── predictor.py
    ├── charts.py
    └── report.py
```

---

## 📊 Dataset

This project uses the **Pima Indians Diabetes Dataset**.

### Input Features

- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

### Target

- **0** → Non-Diabetic
- **1** → Diabetic

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/Rudrajcoder03/Diabetes-Predictor.git
```

### Navigate to the project directory

```bash
cd Diabetes-Predictor
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app.py
```

---

## 📷 Screenshots

> Add screenshots of the following pages after deployment:

- 🏠 Home Dashboard -
- ![Home Dashboard](Dashboard.png)
- 🔍 Prediction Page -
- ![Prediction Page](Prediction.png)
- 📊 Analytics Dashboard -
- ![Analytics Dashboard](Analytics.png)
- 📄 PDF Report -
- ![PDF Report](Report.png)

---

## 🎯 Future Improvements

- User Authentication
- Cloud Database Integration
- Diabetes Trend Tracking
- Email Report Sharing
- Improved Model Accuracy
- Additional Machine Learning Models

---

## ⚠ Disclaimer

This application is developed for **educational purposes only**.

It is **not intended to replace professional medical advice, diagnosis, or treatment**.

Always consult a qualified healthcare professional for medical decisions.

---

## 👨‍💻 Developer

**Rudraj Kumar Nath**

B.Tech – Computer Science & Engineering (Artificial Intelligence)

Gandhi Institute for Technological Advancement (GITA Autonomous College), Bhubaneswar

InternPe Machine Learning Internship Project

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!

Thank you for visiting **Diabetes Predictor**.
