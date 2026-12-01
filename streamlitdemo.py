import streamlit as st


st.title("Signup page")
# st.write("stream lite is a open source application.")
name = st.text_input("enter your name :")
Phone = st.text_input("enter your Phone Number :")
address = st.text_input("enter your address:")
if st.button("Submit"):
  st.success(f"Thank you {name}, your information has been submitted!")
