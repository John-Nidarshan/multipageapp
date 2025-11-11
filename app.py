import streamlit as st

st.set_page_config(page_title="Multi-Page Streamlit Demo", layout="centered")

st.title("🏠 Welcome to the Multi-Page Streamlit App")
st.write("""
This app contains three activities:
1. Calculator  
2. BMI Calculator  
3. Area Calculator  
""")

st.sidebar.success("Select a page from the sidebar ☝️")