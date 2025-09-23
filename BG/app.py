import streamlit as st
import pickle

# Load model
with open("rainfall_model.ipynb", "rb") as file:
    predictions = pickle.load(file)

st.title("Rainfall Predictions Dashboard")

selected_month = st.selectbox("Choose a Month", list(predictions.keys()))
years = list(predictions[selected_month].keys())
predicted_values = list(predictions[selected_month].values())

st.write(f"### Predictions for {selected_month}")
st.line_chart(predicted_values, x=years)

# Optional: Add summary
st.success(f"Showing predicted rainfall for {selected_month} from {years[0]} to {years[-1]}")