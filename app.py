from pathlib import Path
import sys
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
from mahacrimelens.validation import load_and_validate_csv, DatasetValidationError
from mahacrimelens.analysis import total_cases, yearly_summary

st.set_page_config(page_title="MahaCrimeLens", page_icon="📊", layout="wide")
st.title("📊 MahaCrimeLens")
st.caption("Exploratory analytics for aggregated crime statistics")

st.warning(
    "Demo mode: the bundled dataset is synthetic, not official Maharashtra data. "
    "Do not use these values to draw conclusions about real places."
)

uploaded = st.sidebar.file_uploader("Upload an aggregated CSV", type=["csv"])
default_path = ROOT / "data" / "sample" / "crime_data_synthetic.csv"

try:
    if uploaded is not None:
        temp = ROOT / "uploaded_temp.csv"
        temp.write_bytes(uploaded.getvalue())
        df = load_and_validate_csv(temp)
        temp.unlink(missing_ok=True)
        source_label = "Uploaded CSV"
    else:
        df = load_and_validate_csv(default_path)
        source_label = "Bundled synthetic sample"
except (DatasetValidationError, FileNotFoundError, pd.errors.ParserError) as exc:
    st.error(f"Could not load dataset: {exc}")
    st.stop()

st.sidebar.caption(f"Data source: {source_label}")
years = sorted(df["year"].unique())
districts = sorted(df["district"].unique())
categories = sorted(df["crime_category"].unique())

selected_years = st.sidebar.multiselect("Year", years, default=years)
selected_districts = st.sidebar.multiselect("District", districts, default=districts)
selected_categories = st.sidebar.multiselect("Crime category", categories, default=categories)

filtered = df[
    df["year"].isin(selected_years)
    & df["district"].isin(selected_districts)
    & df["crime_category"].isin(selected_categories)
]

if filtered.empty:
    st.info("No rows match the selected filters.")
    st.stop()

c1, c2, c3 = st.columns(3)
c1.metric("Recorded cases in selection", f"{total_cases(filtered):,}")
c2.metric("Districts", filtered["district"].nunique())
c3.metric("Years", filtered["year"].nunique())

left, right = st.columns(2)
with left:
    trend = yearly_summary(filtered)
    st.subheader("Cases by year")
    st.plotly_chart(px.line(trend, x="year", y="cases", markers=True), use_container_width=True)
with right:
    by_category = filtered.groupby("crime_category", as_index=False)["cases"].sum()
    st.subheader("Cases by category")
    st.plotly_chart(px.bar(by_category, x="crime_category", y="cases"), use_container_width=True)

st.subheader("District comparison")
by_district = (filtered.groupby("district", as_index=False)["cases"]
               .sum().sort_values("cases", ascending=False))
st.plotly_chart(px.bar(by_district, x="district", y="cases"), use_container_width=True)

st.subheader("Filtered data")
st.dataframe(filtered, use_container_width=True, hide_index=True)
st.download_button(
    "Download filtered CSV",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="mahacrimelens_filtered.csv",
    mime="text/csv",
)
st.caption("Counts are descriptive only. Recorded cases are not equivalent to underlying crime prevalence.")
