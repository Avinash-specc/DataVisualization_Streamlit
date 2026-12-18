import pandas as pd
import streamlit as st

df = pd.read_csv("AB_NYC_2019.csv")
st.dataframe(df)
st.write(df.shape)
st.title("Airbnb Data Analysis")
st.write("Dataset Shape:", df.shape)
st.write("Statistical Summary")
st.dataframe(df.describe())