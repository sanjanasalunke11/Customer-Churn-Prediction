# 📊 Customer Churn Prediction Dashboard

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green?logo=pandas)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange?logo=scikitlearn)
![XGBoost](https://img.shields.io/badge/XGBoost-Gradient%20Boosting-red)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20Application-ff4b4b?logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green)

---

# 📌 Project Overview

Customer churn is one of the biggest challenges faced by telecom companies. Losing existing customers directly affects revenue and business growth. This project uses Machine Learning techniques to predict whether a customer is likely to leave the telecom service based on customer demographics, subscribed services, contract details, and billing information.

An interactive **Streamlit Dashboard** has also been developed to allow users to enter customer information and receive real-time churn predictions along with business recommendations.

---

# 🎯 Problem Statement

Develop a Machine Learning model capable of predicting customer churn using historical telecom customer data.

The solution should:

- Predict whether a customer will churn
- Compare multiple classification algorithms
- Evaluate model performance using various metrics
- Deploy the best-performing model using Streamlit

---

# 🎯 Project Objectives

- Perform Data Cleaning and Preprocessing
- Conduct Exploratory Data Analysis (EDA)
- Build multiple Machine Learning models
- Compare model performance
- Select the best model
- Develop an interactive Streamlit web application
- Generate business recommendations based on prediction

---

# 📂 Dataset

**Dataset Name**

IBM Telco Customer Churn Dataset

**Dataset Features**

- Customer Demographics
- Internet Service
- Phone Service
- Contract Type
- Payment Method
- Monthly Charges
- Total Charges
- Tenure
- Churn Status

Dataset Size:

- 7043 Customers
- 21 Features

---

# 🛠️ Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- XGBoost
- Joblib
- Streamlit
- VS Code

---

# 📁 Project Structure

```
Customer_churn_prediction/
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│
├── images/
│   ├── feature_importance.png
│   ├── roc_curve_comparison.png
│   ├── streamlit_dashboard.png
│   └── prediction_result.png
│
├── models/
│   ├── best_model.pkl
│   ├── scaler.pkl
│   └── model_columns.pkl
│
├── notebooks/
│   └── customer_churn_prediction.ipynb
│
├── src/
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

# 📊 Exploratory Data Analysis

Several visualizations were created to understand customer behavior.

Some important analyses include:

- Churn Distribution
- Gender vs Churn
- Contract Type vs Churn
- Internet Service vs Churn
- Payment Method vs Churn
- Monthly Charges vs Churn
- Total Charges vs Churn
- Correlation Heatmap

---

# 🤖 Machine Learning Models

The following Machine Learning models were trained and evaluated.

| Model | Accuracy |
|---------|----------|
| Logistic Regression | **80.38%** |
| Decision Tree | 71.86% |
| Random Forest | 78.96% |
| XGBoost | 77.11% |

### ✅ Best Model

**Logistic Regression**

---

# 📈 Model Evaluation

Evaluation Metrics used:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC Score
- Confusion Matrix

---

# ⭐ Key Insights

- Customers with **Month-to-Month Contracts** are more likely to churn.
- Customers using **Fiber Optic Internet** have higher churn.
- Higher **Monthly Charges** increase churn probability.
- Longer customer **Tenure** reduces churn.
- Customers paying through **Electronic Check** tend to churn more frequently.

---

# 📸 Project Screenshots

## Streamlit Dashboard

![Dashboard](images/streamlit_dashboard.png)

---

## Prediction Result

![Prediction](images/prediction_result.png)

---

## Feature Importance

![Feature Importance](images/feature_importance.png)

---

## ROC Curve Comparison

![ROC Curve](images/roc_curve_comparison.png)

---

# 🚀 Streamlit Application

The dashboard allows users to:

- Enter Customer Information
- Enter Billing Details
- Predict Customer Churn
- View Churn Probability
- Receive Business Recommendations

---

# ▶️ How to Run

Clone the repository

```bash
git clone <repository-link>
```

Go to project folder

```bash
cd Customer_churn_prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Streamlit

```bash
python -m streamlit run app/streamlit_app.py
```

---

# 📌 Future Improvements

- Build preprocessing using Scikit-Learn Pipeline
- Deploy on Streamlit Community Cloud
- Hyperparameter Optimization using Optuna
- Add SHAP Explainability
- Customer Segmentation
- Real-time Database Integration
- REST API Deployment

---

# 👩‍💻 Author

**Sanjana Salunke**

Data Science Student

---

# ⭐ If you found this project useful, don't forget to Star the repository!