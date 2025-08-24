import streamlit as st
import pathlib

st.set_page_config(page_title="LifeShare | Organ Donation", layout="wide")

# Load HTML files
index_html = pathlib.Path("index.html").read_text(encoding="utf-8")
thank_html = pathlib.Path("thank-you.html").read_text(encoding="utf-8")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Thank You"])

if page == "Home":
    st.components.v1.html(index_html, height=1500, scrolling=True)
elif page == "Thank You":
    st.components.v1.html(thank_html, height=800, scrolling=True)