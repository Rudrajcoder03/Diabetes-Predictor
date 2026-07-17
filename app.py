import streamlit as st

# ---------------------------------------
# Page Configuration
# ---------------------------------------

st.set_page_config(
    page_title="DiabetesSense AI",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------
# Load CSS
# ---------------------------------------

def load_css():
    try:
        with open("style.css") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        pass

load_css()

# ---------------------------------------
# Sidebar
# ---------------------------------------

with st.sidebar:

    st.markdown("## 🩺 Diabetes Predictor")

    st.caption("AI Powered Healthcare")

    st.divider()

    st.success("🟢 System Ready")

    st.markdown("### Navigation")

    st.info("""
🏠 Dashboard

🔍 Prediction

📊 Analytics

📖 About

👨‍💻 Developer
""")

    st.divider()

    st.markdown("### Project")

    st.write("Machine Learning")

    st.write("Logistic Regression")

    st.write("Pima Indians Diabetes Dataset")

    st.divider()

    st.caption("Version 2.0")

# ---------------------------------------
# Hero Banner
# ---------------------------------------

st.markdown("""
<div class="hero">

<h1>🩺 Diabetes Predictor </h1>

<h3>Intelligent Diabetes Risk Assessment Dashboard</h3>

<p>
AI Powered • Fast • Accurate • Healthcare Analytics
</p>

</div>
""", unsafe_allow_html=True)

st.write("")

# ---------------------------------------
# Badges
# ---------------------------------------

c1, c2, c3 = st.columns(3)

with c1:
    st.success("🤖 AI Powered")

with c2:
    st.info("⚡ Instant Prediction")

with c3:
    st.warning("🎯 81% Accuracy")

st.write("")

# ==========================================================
# KPI SECTION
# ==========================================================

st.markdown("## 📊 Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="🤖 Model",
        value="Logistic Regression",
        delta="Ready"
    )

with col2:
    st.metric(
        label="📈 Accuracy",
        value="81%",
        delta="+2.3%"
    )

with col3:
    st.metric(
        label="🩺 Features",
        value="8",
        delta="Medical Inputs"
    )

with col4:
    st.metric(
        label="⚡ Prediction",
        value="< 1 sec",
        delta="Fast"
    )

st.write("")

# ==========================================================
# WELCOME SECTION
# ==========================================================

left, right = st.columns([2,1])

with left:

    st.markdown("""
### 👋 Welcome to Diabetes Predictor

Diabetes Predictor is a professional Machine Learning application
that predicts diabetes risk using patient health information.

This dashboard has been designed to provide:

- 🤖 AI-powered prediction
- ⚡ Instant results
- 📊 Interactive visualizations
- 📄 Medical report generation
- 💡 Personalized recommendations

Please navigate to the **Prediction** page to begin your assessment.
""")

with right:

    st.info("""
### 📌 Quick Facts

🩺 Dataset

Pima Indians Diabetes

🤖 Algorithm

Logistic Regression

📈 Accuracy

81%

⚡ Response Time

< 1 Second
""")
    
st.divider()

st.markdown("## ⭐ Key Features")

feature1, feature2, feature3 = st.columns(3)

with feature1:

    st.success("""
### 🤖 AI Prediction

Predict diabetes risk instantly using a trained machine learning model.
""")

with feature2:

    st.info("""
### 📊 Analytics

Interactive charts and patient insights powered by Plotly.
""")

with feature3:

    st.warning("""
### 📄 PDF Report

Download a professional prediction report after analysis.
""")
    

# ==========================================================
# HEALTH INSIGHTS
# ==========================================================

st.divider()

st.subheader("💙 Health Insights")

insight1, insight2 = st.columns(2)

with insight1:

    st.container(border=True)

    st.markdown("""
### 🥗 Healthy Lifestyle Tips

- Eat a balanced diet
- Exercise at least **30 minutes** daily
- Drink enough water
- Maintain a healthy weight
- Sleep **7–8 hours**
""")

with insight2:

    st.container(border=True)

    st.markdown("""
### ⚠ Diabetes Risk Factors

- High blood glucose
- High BMI
- Family history
- Lack of physical activity
- Age over 45
""")
    
# ==========================================================
# DASHBOARD STATS
# ==========================================================

st.divider()

st.subheader("📊 Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Patients", "768")

with col2:
    st.metric("Positive Cases", "268")

with col3:
    st.metric("Negative Cases", "500")

# ==========================================================
# AI FEATURES
# ==========================================================

st.divider()

st.subheader("🤖 Why Choose Diabetes Predictor?")

c1, c2, c3 = st.columns(3)

with c1:
    st.container(border=True)

    st.markdown("""
### ⚡ Fast Prediction

Get your diabetes risk prediction in less than **1 second**.
""")

with c2:
    st.container(border=True)

    st.markdown("""
### 🔒 Secure

All calculations happen within the application. No patient information is stored.
""")

with c3:
    st.container(border=True)

    st.markdown("""
### 📈 Smart Analytics

Visualize health insights with interactive charts and easy-to-read summaries.
""")
    
# ==========================================================
# CALL TO ACTION
# ==========================================================

st.divider()

st.subheader("🚀 Ready to Check Your Diabetes Risk?")

st.write(
    "Go to the **Prediction** page from the sidebar and enter your health details to receive an instant AI-powered assessment."
)

if st.button("🔍 Start Prediction"):
    st.success("👉 Select **Prediction** from the left sidebar to begin.")

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    "🩺 Diabetes Predictor • Developed by Rudraj Kumar Nath • Built with Streamlit, Scikit-Learn & Plotly"
)

