
import streamlit as st
import pandas as pd
from datetime import date, timedelta

st.set_page_config(
    page_title="QC Calibration Tracker",
    page_icon="🔧",
    layout="wide"
)

st.title("QC Calibration & Inspection Tracker")
st.caption("Equipment Calibration Management System")

if "equipment" not in st.session_state:
    st.session_state.equipment = pd.DataFrame([
        {
            "Equipment ID": "PRD-001",
            "Equipment Name": "Digital Weighing Balance",
            "Location": "QC Lab",
            "Calibration Due": date.today() + timedelta(days=15),
            "Status": "Active"
        }
    ])

st.subheader("Equipment Dashboard")

df = st.session_state.equipment.copy()
df["Calibration Due"] = pd.to_datetime(df["Calibration Due"]).dt.date

overdue = sum(df["Calibration Due"] < date.today())
upcoming = sum(
    (df["Calibration Due"] >= date.today()) &
    (df["Calibration Due"] <= date.today() + timedelta(days=30))
)

c1, c2, c3 = st.columns(3)
c1.metric("Total Equipment", len(df))
c2.metric("Overdue", overdue)
c3.metric("Due in 30 Days", upcoming)

st.subheader("Equipment Master")
st.dataframe(df, use_container_width=True)

st.subheader("Add Equipment")

with st.form("equipment_form"):
    equipment_id = st.text_input("Equipment ID")
    name = st.text_input("Equipment Name")
    location = st.text_input("Location")
    due_date = st.date_input("Calibration Due Date")
    submitted = st.form_submit_button("Add Equipment")

    if submitted:
        if equipment_id and name and location:
            if equipment_id in df["Equipment ID"].values:
                st.error("Equipment ID already exists.")
            else:
                new_row = pd.DataFrame([{
                    "Equipment ID": equipment_id,
                    "Equipment Name": name,
                    "Location": location,
                    "Calibration Due": due_date,
                    "Status": "Active"
                }])
                st.session_state.equipment = pd.concat(
                    [df, new_row], ignore_index=True
                )
                st.success("Equipment added successfully!")
                st.rerun()
        else:
            st.warning("Please fill all fields.")
                  
