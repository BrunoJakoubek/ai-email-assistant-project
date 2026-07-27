import streamlit as st

st.title("AI Email Assistant")

st.write("Welcome to my first AI application!")

ticket = st.text_area(
    "Paste an email or ticket:",
    height=200,
)

if st.button("Analyze Ticket"):
    if not ticket.strip():
        st.warning("Please enter an email or ticket first.")
    else:
        st.success("Request accepted.")
        st.write(f"Analyzing: {ticket}")
