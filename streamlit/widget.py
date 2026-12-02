import streamlit as st
import pandas as pd

st.title("streamlit txt input")

name=st.text_input("enter your name:")

age=st.slider("select your age : ", 0, 100, 25)

st.write(f"your age is : {age}")

options=['PHP', 'Python', 'Java', 'Dotnet', ]
choice=st.selectbox("choose your favorate language: ", options)
st.write(f"you select {choice}")

if name:
    st.write(f"Hello, {name}") 


data = {
    "name" : ["shuvadeep", "ravindra", "samir", "satya"],
    "age" : [30, 36, 35, 38],
    "city": ["new york", "los angeles", "chicago", "houston"]
}
df=pd.DataFrame(data)
df.to_csv("sampledata.csv")
st.write(df)
upload_files=st.file_uploader("choose a CSV file", type="csv")

if upload_files is not None:
    df=pd.read_csv(upload_files)
    st.write(df)