
import streamlit as st
import pandas as pd

from filters import apply_filters
from charts import (
    show_overview_charts,
    show_booking_trends,
    show_customer_insights,
    show_revenue_analysis,
    show_reservation_analysis,
    show_bonus_charts
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Hotel Booking Analytics",
    page_icon="🏨",
    layout="wide"
)


# ==========================================
# LOAD DATASET
# ==========================================
# ==========================================
# LOAD DATASET
# ==========================================

@st.cache_data
def load_data():

    df = pd.read_csv("data/hotel_bookings_dashboard.csv")

    return df


df = load_data()


# ==========================================
# DASHBOARD HEADING
# ==========================================

st.title("🏨 Hotel Booking Analytics Dashboard")

st.markdown(
    "Analyze hotel bookings, customer behavior, "
    "revenue patterns and cancellations."
)

st.divider()


# ==========================================
# APPLY DASHBOARD FILTERS
# ==========================================

filtered_df = apply_filters(df)


# ==========================================
# KPI CALCULATIONS
# ==========================================

total_bookings = len(filtered_df)

cancellation_rate = (
    filtered_df["is_canceled"].mean() * 100
    if total_bookings > 0 else 0
)

average_adr = (
    filtered_df["adr"].mean()
    if total_bookings > 0 else 0
)

special_requests = (
    filtered_df["total_of_special_requests"].sum()
    if total_bookings > 0 else 0
)

average_lead_time = (
    filtered_df["lead_time"].mean()
    if total_bookings > 0 else 0
)

checked_out_bookings = (
    (filtered_df["reservation_status"] == "Check-Out").sum()
)


# ==========================================
# KPI CARDS
# ==========================================

st.subheader("Dashboard Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Bookings",
    f"{total_bookings:,}"
)

col2.metric(
    "Cancellation Rate",
    f"{cancellation_rate:.2f}%"
)

col3.metric(
    "Average ADR",
    f"${average_adr:.2f}"
)


col4, col5, col6 = st.columns(3)

col4.metric(
    "Average Lead Time",
    f"{average_lead_time:.1f} days"
)

col5.metric(
    "Special Requests",
    f"{special_requests:,}"
)

col6.metric(
    "Checked-Out Bookings",
    f"{checked_out_bookings:,}"
)


# ==========================================
# DASHBOARD CHARTS
# ==========================================


# ==========================================
# DASHBOARD TABS
# ==========================================

st.divider()

tab_overview, tab_trends, tab_customers, tab_revenue, tab_reservations, tab_data, tab_bonus = st.tabs([
    "Overview",
    "Booking Trends",
    "Customer Insights",
    "Revenue Analysis",
    "Reservation Analysis",
    "Data Table",
    "Bonus Analysis"
])


# ==========================================
# TAB 1: OVERVIEW
# ==========================================

with tab_overview:
    show_overview_charts(filtered_df)


# ==========================================
# TAB 2: BOOKING TRENDS
# ==========================================

with tab_trends:
    show_booking_trends(filtered_df)


# ==========================================
# TAB 3: CUSTOMER INSIGHTS
# ==========================================

with tab_customers:
    show_customer_insights(filtered_df)


# ==========================================
# TAB 4: REVENUE ANALYSIS
# ==========================================

with tab_revenue:
    show_revenue_analysis(filtered_df)


# ==========================================
# TAB 5: RESERVATION ANALYSIS
# ==========================================

with tab_reservations:
    show_reservation_analysis(filtered_df)


# ==========================================
# TAB 6: DATA TABLE
# ==========================================

with tab_data:

    st.subheader("Filtered Booking Records")

    st.write(
        f"Showing {len(filtered_df):,} bookings"
    )

    if filtered_df.empty:
        st.warning("No bookings match the selected filters.")

    st.dataframe(
        filtered_df.head(100),
        use_container_width=True
    )

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv_data,
        file_name="filtered_hotel_bookings.csv",
        mime="text/csv"
    )
# ==========================================
# TAB 7: BONUS ANALYSIS
# ==========================================

with tab_bonus:
    show_bonus_charts(filtered_df) 
