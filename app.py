import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Sales Insights Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("data/sample_sales.csv", parse_dates=["order_date"])
    return df

df = load_data()

st.title("📊 Sales Insights Dashboard")
st.caption("Interactive dashboard built with Streamlit. Filter the controls to explore insights from raw data → metrics → visuals.")

# Layout: main content + right-side filters (acts like a sidebar)
content_col, sidebar_col = st.columns([3, 1])

with sidebar_col:
    st.header("Filters")
    min_date, max_date = df["order_date"].min(), df["order_date"].max()
    date_range = st.date_input("Order date range", [min_date, max_date])
    regions = st.multiselect("Region", options=sorted(df["region"].unique()), default=list(sorted(df["region"].unique())))
    categories = st.multiselect("Category", options=sorted(df["category"].unique()), default=list(sorted(df["category"].unique())))
    cust_types = st.multiselect("Customer Type", options=sorted(df["customer_type"].unique()), default=list(sorted(df["customer_type"].unique())))

# Apply filters (using values selected in the right column)
mask = (
    (df["order_date"].between(pd.to_datetime(date_range[0]), pd.to_datetime(date_range[-1]))) &
    (df["region"].isin(regions)) &
    (df["category"].isin(categories)) &
    (df["customer_type"].isin(cust_types))
)
fdf = df.loc[mask].copy()

with content_col:
    # KPIs
    total_rev = float(fdf["revenue"].sum())
    total_units = int(fdf["units_sold"].sum())
    avg_order_val = float(fdf["revenue"].sum() / max(1, fdf["order_id"].nunique()))

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Revenue", f"${total_rev:,.0f}")
    c2.metric("Units Sold", f"{total_units:,}")
    c3.metric("Avg Order Value", f"${avg_order_val:,.2f}")

    st.divider()

    # Charts
    tab1, tab2, tab3 = st.tabs(["Trend", "Breakdowns", "Raw Data"])

    with tab1:
        st.subheader("Revenue Over Time")
        line = fdf.set_index("order_date").resample("W")["revenue"].sum().reset_index()
        st.line_chart(line, x="order_date", y="revenue")

    with tab2:
        st.subheader("Category & Region Performance")
        group = fdf.groupby(["category", "region"], as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
        st.bar_chart(group, x="category", y="revenue", color="region")

        st.subheader("Customer Type Mix")
        mix = fdf.groupby("customer_type", as_index=False)["revenue"].sum()
        st.bar_chart(mix, x="customer_type", y="revenue")

    with tab3:
        st.subheader("Preview Raw Data")
        st.dataframe(fdf.sort_values("order_date", ascending=False), use_container_width=True)

    st.divider()
    with st.expander("About this dashboard / How it was built"):
        st.markdown("""
        **Pipeline**: Raw CSV → Pandas cleaning/aggregation → KPI definitions → Streamlit UI for interactive slicing.
        **Try this for your write-up**:
        - *Business Goal*: Identify revenue trends, top categories/regions, and customer mix.
        - *Stakeholders*: Sales Ops, Regional Managers.
        - *Actions*: Re-allocate inventory to high-growth regions; target 'New' customers with accessories bundles.
        """)


