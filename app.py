import streamlit as st
import pandas as pd
import numpy as np
import pickle

#  Must be the first Streamlit command
st.set_page_config(page_title="Beetroot Price Prediction", page_icon="🥕", layout="centered")

# Step 1️⃣: Load saved model
@st.cache_resource
def load_model():
    with open("beetroot_price_model.pkl", "rb") as f:
        model = pickle.load(f)
    return model

model = load_model()

# Step 2️⃣: Load dataset only for column info (no preprocessing)
@st.cache_data
def load_data():
    df = pd.read_csv("beetroot_Price.csv")
    return df

df = load_data()
target_col = "avg_price"

# Detect feature columns (same structure as training data)
X = df.drop(columns=[target_col])
numeric_features = X.select_dtypes(include=[np.number]).columns.tolist()
categorical_features = X.select_dtypes(exclude=[np.number]).columns.tolist()

# Step 3️⃣: Streamlit UI
st.title("🥕 Beetroot Price Prediction App")
st.markdown("Enter the required feature values below to predict **Average Beetroot Price (₹)**")

# Collect user input
user_input = {}

# For categorical columns — dropdown
for col in categorical_features:
    options = sorted(df[col].dropna().unique().tolist())
    user_input[col] = st.selectbox(f"Select {col}:", options)

# For numeric columns — number input
for col in numeric_features:
    median_val = float(df[col].median()) if not df[col].isnull().all() else 0.0
    user_input[col] = st.number_input(f"Enter {col}:", value=median_val)

# Step 4️⃣: Prediction
if st.button("Predict Price"):
    input_df = pd.DataFrame([user_input])
    prediction = model.predict(input_df)[0]
    st.success(f"Predicted Average Beetroot Price: ₹{prediction:.2f}")

st.markdown("---")
st.caption("Developed using Streamlit & Scikit-learn")
