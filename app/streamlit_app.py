import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Customer Churn Prediction", page_icon="📊", layout="wide")

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model = joblib.load(os.path.join(BASE_DIR, "models", "best_model.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR, "models", "scaler.pkl"))
model_columns = joblib.load(os.path.join(BASE_DIR, "models", "model_columns.pkl"))

st.title("📊 Customer Churn Prediction Dashboard")

st.markdown("""
Welcome to the **Customer Churn Prediction Dashboard**.

This application uses **Machine Learning** to predict whether a telecom customer is likely to leave the service based on customer demographics, subscribed services, and billing information.

Fill in the customer details below and click **Predict Churn** to view the prediction, confidence score, and recommended business actions.
""")

st.divider()

st.header("👤 Customer Information")

col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Gender", ["Male", "Female"])
    senior = st.selectbox("Senior Citizen", [0, 1])
    partner = st.selectbox("Partner", ["Yes", "No"])
    dependents = st.selectbox("Dependents", ["Yes", "No"])
    tenure = st.number_input("Tenure (Months)", 0, 100, 1)
    phone = st.selectbox("Phone Service", ["Yes", "No"])
    multiple = st.selectbox("Multiple Lines", ["Yes", "No", "No phone service"])

with col2:
    internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    security = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
    backup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"])
    device = st.selectbox("Device Protection", ["Yes", "No", "No internet service"])
    support = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])
    tv = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
    movies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])

st.header(" 💳 Billing Information")

col3, col4 = st.columns(2)

with col3:
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    paperless = st.selectbox("Paperless Billing", ["Yes", "No"])

with col4:
    payment = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

    monthly = st.number_input("Monthly Charges", 0.0, 200.0, 50.0)
    total = st.number_input("Total Charges", 0.0, 10000.0, 100.0)

if st.button("🚀 Predict Customer Churn", use_container_width=True):

    input_dict = {
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": device,
        "TechSupport": support,
        "StreamingTV": tv,
        "StreamingMovies": movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }

    input_df = pd.DataFrame([input_dict])

    input_df = pd.get_dummies(input_df)

    input_df = input_df.reindex(columns=model_columns, fill_value=0)

    input_scaled = scaler.transform(input_df)

    prediction = model.predict(input_scaled)[0]

    probability = model.predict_proba(input_scaled)[0][1]

    st.markdown("---")

    st.markdown("## 📈 Prediction Result")

if prediction == 1:

    st.error("🔴 High Risk Customer")

    st.progress(int(probability * 100))

    st.metric(
        label="Churn Probability",
        value=f"{probability*100:.2f}%"
    )

    st.warning("""
### 📢 Recommendation

• Contact the customer immediately.

• Offer a loyalty discount.

• Recommend a long-term contract.

• Provide personalized customer support.
""")

else:

    st.success("🟢 Low Risk Customer")

    st.progress(int((1 - probability) * 100))

    st.metric(
        label="Customer Retention Probability",
        value=f"{(1-probability)*100:.2f}%"
    )

    st.info("""
### 👍 Recommendation

• Maintain regular engagement.

• Offer loyalty rewards.

• Recommend premium services.

• Continue current customer experience.
""")
st.divider()

st.markdown("""
---
### 👨‍💻 Developed By

**Sanjana Salunke**

Data Science Student

Customer Churn Prediction using Machine Learning

Python • Scikit-Learn • XGBoost • Streamlit
""")
    