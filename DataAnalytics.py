import pandas as pd
import streamlit as st

df = pd.read_csv("Data.csv")
st.DataFrame(df)