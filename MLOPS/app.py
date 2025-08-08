import streamlit as streamlit
import requests
mathmark=st.number_input("Enter maths mark")
sciencemark=st.number_input("Enter science mark")
engmark=st.number_input("Enter eng mark")
marks=[mathmark,sciencemark,engmark]
if st.button("Predict Result"):
    response=requests.post("http://localhost:8000/predict",json={"marks":marks})
    if response.status_code==200:
        result=response.json().get("Prediction")
        if result==1:
            st.sucess("Passed")
        else
            st.error("Fail")
