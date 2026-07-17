import streamlit as st
import pandas as pd
from utils.predictor import predict_diabetes
from utils.charts import create_gauge, probability_chart
from utils.report import generate_report

st.set_page_config(
    page_title="Prediction",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Diabetes Risk Assessment")

st.caption("Enter patient health information below.")

st.divider()

col1,col2=st.columns(2)

with col1:

    st.subheader("👤 Personal Information")

    pregnancies=st.number_input(
        "Pregnancies",
        min_value=0,
        max_value=20,
        value=1
    )

    age=st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=25
    )

with col2:

    st.subheader("❤️ Health Metrics")

    glucose=st.number_input(
        "Glucose",
        value=100
    )

    blood_pressure=st.number_input(
        "Blood Pressure",
        value=70
    )

col3,col4=st.columns(2)

with col3:

    st.subheader("💉 Medical Data")

    skin=st.number_input(
        "Skin Thickness",
        value=20
    )

    insulin=st.number_input(
        "Insulin",
        value=79
    )

with col4:

    st.subheader("📊 Other Details")

    bmi=st.number_input(
        "BMI",
        value=25.0
    )

    pedigree=st.number_input(
        "Diabetes Pedigree Function",
        value=0.5
    )

st.divider()

predict=st.button(
    "🔍 Analyze Health Risk",
    use_container_width=True
)

if predict:

    features=[
        pregnancies,
        glucose,
        blood_pressure,
        skin,
        insulin,
        bmi,
        pedigree,
        age
    ]

    prediction,probability=predict_diabetes(features)

    st.divider()

    if prediction==1:

        st.error("⚠ High Risk of Diabetes")

    else:

        st.success("✅ Low Risk of Diabetes")

    st.progress(float(probability))

    st.metric(
    "Risk Probability",
    f"{probability*100:.2f}%"
   )

    st.write("")

    left,right=st.columns(2)

    with left:

     st.plotly_chart(
        create_gauge(probability),
        use_container_width=True
    )

    with right:

     st.plotly_chart(
        probability_chart(probability),
        use_container_width=True
    )

    st.divider()

    st.subheader("💡 Personalized Recommendations")

    if prediction==1:
     st.error("""
    ⚠ High Risk

    ✔ Reduce sugar intake

    ✔ Daily exercise

    ✔ Consult a doctor

    ✔ Monitor glucose regularly

    ✔ Maintain healthy BMI
    """)

    else:

     st.success("""
     🎉 Low Risk

     ✔ Continue healthy diet

     ✔ Stay active

     ✔ Exercise regularly

     ✔ Drink enough water

     ✔ Maintain weight
     """)

     st.balloons()

     st.divider()

     st.subheader("🧾 Patient Summary")

     summary={
     "Pregnancies":pregnancies,
     "Glucose":glucose,
     "Blood Pressure":blood_pressure,
     "Skin Thickness":skin,
     "Insulin":insulin,
     "BMI":bmi,
     "Pedigree":pedigree,
     "Age":age
}

     st.table(summary)

     pdf_file = generate_report(
        summary,
        prediction,
        probability
     )

# Download Button
    with open(pdf_file, "rb") as file:
        st.download_button(
            label="📄 Download Medical Report",
            data=file,
            file_name="Diabetes_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )


