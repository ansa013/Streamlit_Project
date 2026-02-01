import streamlit as st 
import pandas as pd 

st.title("Temperature Converter")

name = st.text_input("Enter your name")
st.write("Name:",name)

age = st.number_input("Enter your age, min_value=0")
st.write("Age", age)

city = st.selectbox("Select city", ["Lahore", "Karachi", "Islamabad"])

if city == "Lahore":
    st.write("Population: High")
elif city == "Karachi":
    st.write("Population: Very High")
else:
    st.write("Population: Medium")

Temperature = st.slider("Select Temperature", -1,10)
st.write(Temperature)

celsius = st.number_input("Enter temperature in Celsius")
show_fahrenheit = st.checkbox("Show Fahrenheit?")
if show_fahrenheit:
    fahrenheit = (celsius * 9/5) +32
    st.write(f"{celsius}°C = {fahrenheit}°F")
else:
    st.write(f"{celsius}°C (Fahrenheit hidden)")

file = st.file_uploader("Upload a CSV file")
if file is not None:
    df = pd.read_csv(file)
    st.write("Uploaded file preview:")
    st.write(df)


