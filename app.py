import streamlit as st

from database import DB_FILE, save
from main import ROOT, process

st.title("Intelligent Maintenance Agent")
text = st.text_area("Enter complaint")

if st.button("Submit"):
    if not text.strip():
        st.warning("Complaint cannot be empty.")
    else:
        item, method = process(text.strip())
        st.json(item.to_dict())
        number = save(item, method, ROOT / DB_FILE)
        st.success(f"Saved. ID: {number} (classified by: {method})")
