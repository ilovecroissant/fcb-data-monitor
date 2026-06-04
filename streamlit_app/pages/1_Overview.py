import streamlit as st
import requests
import os

API = os.getenv("API_BASE_URL", "http://localhost:8000")

st.title("Overview")

# TODO Week 4: KPI cards — total spend, active warehouses, top user
st.info("Connect FastAPI backend and implement KPI cards here.")
