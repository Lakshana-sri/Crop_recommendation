import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("crop_recommender.pkl")

st.set_page_config(page_title="AI Crop Recommendation", page_icon="🌱")

st.title("🌱 AI-Based Crop Recommendation System")
st.write("Enter soil and weather parameters to get the best crop recommendation.")

# Sidebar for input values
st.sidebar.header("Input Parameters")

N = st.sidebar.number_input("Nitrogen (N)", 0, 200, 50)
P = st.sidebar.number_input("Phosphorus (P)", 0, 200, 50)
K = st.sidebar.number_input("Potassium (K)", 0, 200, 50)
temperature = st.sidebar.number_input("Temperature (°C)", 0.0, 50.0, 25.0)
humidity = st.sidebar.number_input("Humidity (%)", 0.0, 100.0, 60.0)
ph = st.sidebar.number_input("pH Value", 0.0, 14.0, 6.5)
rainfall = st.sidebar.number_input("Rainfall (mm)", 0.0, 500.0, 100.0)

if st.button("Recommend Crop"):
    input_data = pd.DataFrame([[N, P, K, temperature, humidity, ph, rainfall]],
                              columns=["N", "P", "K", "temperature", "humidity", "ph", "rainfall"])
    prediction = model.predict(input_data)[0]
    st.success(f"✅ Recommended Crop: **{prediction}**")
