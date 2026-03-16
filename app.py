import streamlit as st
import pandas as pd
from streamlit_autorefresh import st_autorefresh

st.set_page_config(layout="wide")

st.title("🏭 QC Inspection Dashboard")

# Auto refresh every 10 seconds
st_autorefresh(interval=10000, key="datarefresh")

# Google Sheet CSV link
SHEET_URL = "https://docs.google.com/spreadsheets/d/1O-k99IblxJDj6cfIQHznV4tatvXWN43y/export?format=csv&gid=1621945154"

# ================= LOAD DATA =================
@st.cache_data(ttl=5)
def load_data():

    df = pd.read_csv(SHEET_URL, skiprows=3)

    df = df.dropna(how="all")

    if "Sr No. Range" in df.columns:
        df = df[df["Sr No. Range"].notna()]

    return df


df = load_data()

# ================= KPI SECTION =================
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Inspected", int(df["Inspected Today"].sum()))
col2.metric("QC Pass", int(df["QC Pass Qty"].sum()))
col3.metric("Rework", int(df["Rework Qty"].sum()))
col4.metric("Pending", int(df["Pending Qty"].sum()))

st.markdown("---")

# ================= COLOR HIGHLIGHT =================
def highlight_rework(val):
    if val > 0:
        return "background-color:#f8d7da"
    return ""

def highlight_pending(val):
    if val > 0:
        return "background-color:#fff3cd"
    return ""

styled_df = df.style.applymap(highlight_rework, subset=["Rework Qty"])\
                    .applymap(highlight_pending, subset=["Pending Qty"])

st.dataframe(styled_df, use_container_width=True)