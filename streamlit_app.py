
import streamlit as st

st.set_page_config(
    page_title="CivicLens AI",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ CivicLens AI")
st.subheader("AI-Powered Civic Issue Reporting System")

st.write(
    "Report civic problems like potholes, garbage, "
    "water leakage and damaged roads."
)

st.divider()

st.header("Submit a Civic Complaint")

name = st.text_input("Citizen Name")
location = st.text_input("Issue Location")

issue = st.selectbox(
    "Select Issue",
    [
        "Pothole",
        "Garbage",
        "Water Leakage",
        "Street Light",
        "Road Damage",
        "Other"
    ]
)

description = st.text_area("Describe the Problem")

if st.button("Submit Complaint"):
    if name and location and description:
        st.success("Complaint submitted successfully!")
        st.write("Issue:", issue)
        st.write("Location:", location)
    else:
        st.warning("Please fill all required fields.")
