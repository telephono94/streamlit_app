import streamlit as st

st.title("Meine erste Streamlit App 🚀")

name = st.text_input("Wie heißt du?")

if st.button("Sag Hallo"):
    st.write(f"Hallo {name}! Schön, dass du hier bist 😊")
