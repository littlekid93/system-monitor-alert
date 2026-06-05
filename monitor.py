import streamlit as st
import psutil
import time

st.title("🖥️ System Monitor & Alert")
st.write("Surveillance en temps réel")

cpu = psutil.cpu_percent()
ram = psutil.virtual_memory().percent

st.metric("CPU Usage", f"{cpu}%")
st.metric("RAM Usage", f"{ram}%")

# Simulation d'alertes
if cpu > 80:
    st.error("⚠️ CPU élevé !")