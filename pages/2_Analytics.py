import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------
# Page Config
# ---------------------------

st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Diabetes Dataset Analytics")
st.caption("Explore insights from the Pima Indians Diabetes Dataset.")

st.divider()

# ---------------------------
# Load Dataset
# ---------------------------

df = pd.read_csv("diabetes.csv")

# ---------------------------
# KPI Cards
# ---------------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("👥 Total Patients", len(df))

with c2:
    st.metric("🩺 Features", len(df.columns) - 1)

with c3:
    st.metric("✅ Positive Cases", int(df["Outcome"].sum()))

with c4:
    st.metric("❌ Negative Cases", int(len(df) - df["Outcome"].sum()))

st.divider()

# ---------------------------
# Dataset Preview
# ---------------------------

st.subheader("📄 Dataset Preview")
st.dataframe(df.head())

st.divider()

# ---------------------------
# Age Distribution
# ---------------------------

st.subheader("🎂 Age Distribution")

fig = px.histogram(
    df,
    x="Age",
    nbins=20,
    title="Age Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# ---------------------------
# BMI Distribution
# ---------------------------

st.subheader("⚖ BMI Distribution")

fig = px.histogram(
    df,
    x="BMI",
    nbins=20,
    title="BMI Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# ---------------------------
# Glucose Distribution
# ---------------------------

st.subheader("🍬 Glucose Distribution")

fig = px.histogram(
    df,
    x="Glucose",
    nbins=20,
    title="Glucose Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# ---------------------------
# Diabetes Outcome
# ---------------------------

st.subheader("🍩 Diabetes Outcome")

count = df["Outcome"].value_counts().reset_index()
count.columns = ["Outcome", "Count"]

count["Outcome"] = count["Outcome"].replace({
    0: "Healthy",
    1: "Diabetic"
})

fig = px.pie(
    count,
    names="Outcome",
    values="Count",
    hole=0.45,
    title="Healthy vs Diabetic"
)

st.plotly_chart(fig, use_container_width=True)

# ---------------------------
# Correlation Heatmap
# ---------------------------

st.subheader("🔥 Correlation Heatmap")

corr = df.corr(numeric_only=True)

fig = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale="Blues",
    title="Feature Correlation"
)

st.plotly_chart(fig, use_container_width=True)

# ---------------------------
# Footer
# ---------------------------

st.divider()

st.caption(
    "📊 Analytics | Diabetes Predictor | Developed by Rudraj Kumar Nath"
)