import streamlit as st
import numpy as np
import joblib
import pandas as pd

# Load the trained model
model = joblib.load('calories_model.pkl')

# Streamlit app title
st.title("🔥 Calories Burned Predictor")
st.markdown("Enter your exercise and body details:")

# User Inputs
gender = st.selectbox("Gender", ["Male", "Female"])
age = st.slider("Age", 10, 80, 25)
height = st.number_input("Height (in cm)", min_value=100.0, max_value=250.0, value=170.0)
weight = st.number_input("Weight (in kg)", min_value=30.0, max_value=200.0, value=60.0)
duration = st.slider("Exercise Duration (minutes)", 1, 180, 30)

# Backend auto-fill: Defaults based on gender
if gender == "Male":
    heart_rate = 110
    body_temp = 37.5
else:
    heart_rate = 100
    body_temp = 37.0

# Gender encoding
gender_val = 1 if gender == 'Male' else 0

# Input for prediction
input_data = np.array([[gender_val, age, height, weight, duration, heart_rate, body_temp]])

# Predict button
if st.button("💪 Predict Calories Burned"):
    prediction = model.predict(input_data)[0]
    st.success(f"🔥 Estimated Calories Burned: {prediction:.2f} kcal")

    # 📈 Calories Burned Over Time (inside button block)
    st.markdown("### 📈 Calories Burned Over Time")
    minute_range = list(range(5, duration + 1, 5))
    calories_over_time = [prediction * (m / duration) for m in minute_range]
    chart_df = pd.DataFrame({'Minutes': minute_range, 'Calories Burned': calories_over_time})
    st.line_chart(chart_df.set_index('Minutes'))