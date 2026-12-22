
import streamlit as st
from classifier import classify_ticket

st.title("Support Ticket Classifier")

st.write("Enter a customer message to classify it.")

message = st.text_area("Customer Message")

if st.button("Classify Ticket"):
    if not message.strip():
        st.warning("Please enter a customer message.")

    else:
        try:
            result = classify_ticket(message)

            st.subheader("Classification Result")

            st.json(result)

        except Exception as e:
            st.error(f"Unable to classify ticket: {e}")
