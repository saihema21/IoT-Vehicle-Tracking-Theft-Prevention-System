import streamlit as st
import pandas as pd
import folium
from datetime import datetime
from streamlit_folium import st_folium

from vehicle_simulator import generate_location
from geofence import check_geofence
from alerts import theft_alert
from report_generator import generate_pdf

# ---------------------------
# Page Configuration
# ---------------------------

st.set_page_config(
    page_title="IoT Vehicle Tracking",
    page_icon="🚗",
    layout="wide"
)

# ---------------------------
# Title
# ---------------------------

st.title("🚗 IoT Vehicle Tracking & Theft Prevention System")
st.markdown("---")

# ---------------------------
# Session State
# ---------------------------

if "lat" not in st.session_state:
    st.session_state.lat, st.session_state.lon = generate_location()

# ---------------------------
# Move Vehicle Button
# ---------------------------

if st.button("🚗 Move Vehicle"):
    st.session_state.lat, st.session_state.lon = generate_location()

lat = st.session_state.lat
lon = st.session_state.lon

# ---------------------------
# Geofence Check
# ---------------------------

is_safe = check_geofence(lat, lon)

# ---------------------------
# Alert Status
# ---------------------------

alert_message = theft_alert(is_safe)

# ---------------------------
# Vehicle Information
# ---------------------------

st.subheader("📍 Vehicle Information")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Latitude",
        round(lat, 6)
    )

with col2:
    st.metric(
        "Longitude",
        round(lon, 6)
    )

# ---------------------------
# Vehicle Status
# ---------------------------

st.subheader("🚦 Vehicle Status")

if is_safe:
    st.success(alert_message)
else:
    st.error(alert_message)

# ---------------------------
# Live Map
# ---------------------------

st.subheader("🗺️ Live Vehicle Location")

vehicle_map = folium.Map(
    location=[lat, lon],
    zoom_start=15
)

folium.Marker(
    [lat, lon],
    popup="Vehicle Location",
    tooltip="🚗 Vehicle"
).add_to(vehicle_map)

st_folium(
    vehicle_map,
    width=1000,
    height=500
)

# ---------------------------
# Create Log Data
# ---------------------------

timestamp = datetime.now().strftime(
    "%Y-%m-%d %H:%M:%S"
)

log_data = pd.DataFrame({
    "Timestamp": [timestamp],
    "Latitude": [lat],
    "Longitude": [lon],
    "Status": [alert_message]
})

# ---------------------------
# Display Log
# ---------------------------

st.subheader("📊 Latest Vehicle Log")

st.dataframe(
    log_data,
    use_container_width=True
)

# ---------------------------
# Save Log
# ---------------------------

try:
    existing = pd.read_csv("data/vehicle_log.csv")
    updated = pd.concat(
        [existing, log_data],
        ignore_index=True
    )
    updated.to_csv(
        "data/vehicle_log.csv",
        index=False
    )
except:
    log_data.to_csv(
        "data/vehicle_log.csv",
        index=False
    )

# ---------------------------
# PDF Report
# ---------------------------

st.subheader("📄 Generate Vehicle Report")

if st.button("Generate PDF Report"):

    generate_pdf(
        lat,
        lon,
        alert_message
    )

    st.success(
        "✅ PDF Report Generated Successfully!"
    )

# ---------------------------
# Download CSV
# ---------------------------

st.subheader("📥 Download Logs")

with open("data/vehicle_log.csv", "rb") as file:
    st.download_button(
        label="Download CSV Log",
        data=file,
        file_name="vehicle_log.csv",
        mime="text/csv"
    )

# ---------------------------
# Footer
# ---------------------------

st.markdown("---")

st.caption(
    "Developed using Streamlit, Python, Folium, Geopy and ReportLab"
)