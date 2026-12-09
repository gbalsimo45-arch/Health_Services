import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Barangay Health Service Analytics", page_icon="🏥", layout="wide")
st.title("🏥 Barangay Health Service Analytics Dashboard")

DATA_PATH = Path(__file__).parent / "data" / "sample_barangay_health_services_500.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)
    data["Visit_Date"] = pd.to_datetime(data["Visit_Date"], errors="coerce")
    return data

try:
    df = load_data()
except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()

st.sidebar.header("Dashboard Filters")
barangay_options = sorted(df["Barangay"].dropna().unique())
service_options = sorted(df["Service_Type"].dropna().unique())
selected_barangays = st.sidebar.multiselect("Barangay", barangay_options, default=barangay_options)
selected_services = st.sidebar.multiselect("Health Service", service_options, default=service_options)
min_date, max_date = df["Visit_Date"].min().date(), df["Visit_Date"].max().date()
date_range = st.sidebar.date_input("Visit date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)

filtered = df[df["Barangay"].isin(selected_barangays) & df["Service_Type"].isin(selected_services)].copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    filtered = filtered[(filtered["Visit_Date"].dt.date >= date_range[0]) & (filtered["Visit_Date"].dt.date <= date_range[1])]

st.header("Figure 1. Barangay Health Service Analytics Dashboard Overview")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Patient visit records", f"{len(filtered):,}")
c2.metric("Health service types", filtered["Service_Type"].nunique())
c3.metric("Barangays represented", filtered["Barangay"].nunique())
c4.metric("Average waiting time", f"{filtered['Waiting_Time_Minutes'].mean():.1f} min" if len(filtered) else "—")
if len(filtered):
    daily = filtered.groupby("Visit_Date").size().reset_index(name="Patient Visits")
    st.plotly_chart(px.line(daily, x="Visit_Date", y="Patient Visits", title="Patient Visit Trends"), use_container_width=True)
    service_counts = filtered["Service_Type"].value_counts().reset_index()
    service_counts.columns = ["Service Type", "Visits"]
    st.plotly_chart(px.bar(service_counts, x="Service Type", y="Visits", title="Service Utilization"), use_container_width=True)
else:
    st.info("No records match the selected filters.")

st.divider()
st.header("Figure 2. Health Service Dataset Exploration")
st.write(f"Dataset preview · {len(filtered):,} records · {filtered.shape[1]} variables")
st.dataframe(filtered.head(20), use_container_width=True)
missing = filtered.isna().sum().reset_index()
missing.columns = ["Variable", "Missing Values"]
st.plotly_chart(px.bar(missing, x="Variable", y="Missing Values", title="Missing Values Analysis"), use_container_width=True)
st.write("Descriptive statistics")
st.dataframe(filtered.describe(include="all").T, use_container_width=True)

st.divider()
st.header("Figure 3. Patient Visit Trends and Health Service Utilization")
if len(filtered):
    daily = filtered.groupby("Visit_Date").size().reset_index(name="Patient Visits")
    st.plotly_chart(px.line(daily, x="Visit_Date", y="Patient Visits", markers=True, title="Daily Patient Visits"), use_container_width=True)
    service = filtered["Service_Type"].value_counts().reset_index()
    service.columns = ["Service Type", "Number of Visits"]
    st.plotly_chart(px.bar(service, x="Service Type", y="Number of Visits", color="Service Type", title="Distribution of Health Services"), use_container_width=True)
else:
    st.info("No records match the selected filters.")

st.divider()
st.header("Figure 4. Patient Distribution by Age Group")
age_counts = filtered["Age_Group"].value_counts().reindex(["0–5", "6–12", "13–19", "20–59", "60+"], fill_value=0).reset_index()
age_counts.columns = ["Age Group", "Patients"]
st.plotly_chart(px.pie(age_counts, names="Age Group", values="Patients", title="Health Service Users by Age Group"), use_container_width=True)
st.dataframe(age_counts, use_container_width=True)

st.divider()
st.header("Figure 5. Management Insights and Healthcare Resource Planning Recommendations")
if len(filtered):
    service_counts = filtered["Service_Type"].value_counts()
    busiest = service_counts.index[0] if len(service_counts) else "No service data"
    busiest_count = int(service_counts.iloc[0]) if len(service_counts) else 0
    busiest_day = filtered.groupby(filtered["Visit_Date"].dt.day_name()).size().sort_values(ascending=False)
    top_day = busiest_day.index[0] if len(busiest_day) else "Not available"
    top_age = filtered["Age_Group"].value_counts().index[0]
    avg_wait = filtered["Waiting_Time_Minutes"].mean()
    st.markdown(f"- **Most utilized service:** {busiest} ({busiest_count} visits). Review staff and supply requirements.")
    st.markdown(f"- **Most represented age group:** {top_age}. Review age-appropriate services and supplies.")
    st.markdown(f"- **Busiest recorded weekday:** {top_day}. Compare staff schedules with recorded demand.")
    st.markdown(f"- **Average waiting time:** {avg_wait:.1f} minutes. Review patient flow if waiting times are high.")
    st.warning("These are descriptive insights from synthetic sample data, not confirmed staffing instructions. Validate with authorized records and health personnel.")
else:
    st.info("No records match the selected filters.")

st.download_button("Download filtered records (CSV)", filtered.to_csv(index=False).encode("utf-8"), "health_services_filtered.csv", "text/csv")
st.caption("Synthetic sample data for development and demonstration only. Replace with authorized, anonymized records before research use.")
