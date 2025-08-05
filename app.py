
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("rf_model_streamlit.pkl")

st.title("Job Change Prediction")

# Example input
age = st.slider("Age", 18, 60, 30)
education = st.selectbox("Education Level", ["High School", "Bachelor’s", "Master’s"])
experience = st.number_input("Years of Experience", 0, 20, 3)

# Convert input to dataframe
input_df = pd.DataFrame({
    "age": [age],
    "education_level": [education],
    "experience": [experience]
})

if st.button("Predict"):
    prediction = model.predict(input_df)
    st.write(f"Prediction: {'Will Change Job' if prediction[0]==1 else 'Will Stay'}")
