import streamlit as st

st.title("Rainfall Prediction App")
st.write("Enter weather details below")

location = st.text_input("Location")
min_temp = st.number_input("MinTemp")
max_temp = st.number_input("MaxTemp")
rainfall = st.number_input("Rainfall")
evaporation = st.number_input("Evaporation")
sunshine = st.number_input("Sunshine")
windgustspeed = st.number_input("WindGustSpeed")
humidity9am = st.number_input("Humidity9am")
humidity3pm = st.number_input("Humidity3pm")
pressure9am = st.number_input("Pressure9am")
pressure3pm = st.number_input("Pressure3pm")
raintoday = st.selectbox("RainToday", ["Yes", "No"])

if st.button("Predict"):
    st.success("Prediction logic will go here")
