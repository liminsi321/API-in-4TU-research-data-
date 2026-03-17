import streamlit as st

## basic element
st.title("dataset monitoring dashboard")
st.write("data from 4TU.Research data API")

## request the data using API
import  requests
url="https://data.4tu.nl/v2/articles"

response = requests.get(url)
data =  response.json()

## processing the data
import pandas as pd
df=pd.DataFrame(data)

## Visualize the data

st.dataframe(df)



