
import streamlit as st
import pandas as pd


def apply_filters(df):

    st.sidebar.header("Dashboard Filters")

    filtered_df = df.copy()

    if df.empty:
        st.sidebar.info("No data available to filter.")
        return filtered_df

    # ==========================================
    # CREATE ARRIVAL DATE FOR MONTHLY FILTERING
    # ==========================================

    month_order = {
        "January": 1,
        "February": 2,
        "March": 3,
        "April": 4,
        "May": 5,
        "June": 6,
        "July": 7,
        "August": 8,
        "September": 9,
        "October": 10,
        "November": 11,
        "December": 12
    }

    filtered_df["_arrival_month_date"] = pd.to_datetime(
        {
            "year": filtered_df["arrival_date_year"],
            "month": filtered_df["arrival_date_month"].map(month_order),
            "day": 1
        },
        errors="coerce"
    )

    # ==========================================
    # DETECT COLUMN TYPES
    # ==========================================

    categorical_columns = [
        col for col in df.columns
        if (
            df[col].dtype == "object"
            or isinstance(df[col].dtype, pd.CategoricalDtype)
            or pd.api.types.is_string_dtype(df[col])
        )
        and df[col].nunique(dropna=True) <= 100
    ]

    text_columns = [
        col for col in df.columns
        if (
            df[col].dtype == "object"
            or pd.api.types.is_string_dtype(df[col])
        )
    ]

    # ==========================================
    # RESET FILTERS
    # ==========================================

    if st.sidebar.button("Reset / Clear Filters"):

        for key in list(st.session_state.keys()):
            if key.startswith("dynamic_filter_"):
                del st.session_state[key]

        st.rerun()

    # ==========================================
    # DATE RANGE FILTER
    # ==========================================

    valid_dates = filtered_df["_arrival_month_date"].dropna()

    if not valid_dates.empty:

        min_date = valid_dates.min().date()
        max_date = valid_dates.max().date()

        st.sidebar.caption(
            "Select the period in which guests are scheduled to arrive."
        )

        selected_dates = st.sidebar.date_input(
            "Arrival Date Range (Monthly)",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
            key="dynamic_filter_dates"
        )

        if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:

            start_date, end_date = selected_dates

            filtered_df = filtered_df[
                filtered_df["_arrival_month_date"].dt.date.between(
                    start_date,
                    end_date
                )
            ]

    # ==========================================
    # NUMERICAL RANGE FILTERS
    # ==========================================

        numerical_filter_columns = [
            "adr",
        ]

        filter_descriptions = {
            "adr": (
                "Average Daily Rate: average revenue earned per occupied "
                "room per day. It is not the total booking cost."
                    )
            }            

        filter_labels = {
            "adr": "ADR (Average Daily Rate)"
        }

    # Set a practical display limit for ADR
        numeric_filter_max = {
            "adr": 300
        }

            with st.sidebar.expander("Numerical Filters", expanded=False):

                for column in numerical_filter_columns:

                    if column not in df.columns:
                    continue

                    values = pd.to_numeric(
                    df[column],
                    errors="coerce"
                    ).dropna()

                    if values.empty:
                    continue

                    min_value = float(values.min())

        # Use custom maximum where specified
                    max_value = numeric_filter_max.get(
                    column,
                    float(values.max())
                    )

        if min_value >= max_value:
            continue

        st.caption(filter_descriptions[column])

        selected_range = st.slider(
            filter_labels[column],
            min_value=min_value,
            max_value=max_value,
            value=(min_value, max_value),
            key=f"dynamic_filter_numeric_{column}"
        )

        numeric_values = pd.to_numeric(
            filtered_df[column],
            errors="coerce"
        )

        filtered_df = filtered_df[
            numeric_values.between(
                selected_range[0],
                selected_range[1]
            )
        ]

    # ==========================================
    # CATEGORICAL FILTERS
    # ==========================================

    if categorical_columns:

        with st.sidebar.expander("Category Filters"):

            for column in categorical_columns:

                options = sorted(
                    df[column].dropna().astype(str).unique().tolist()
                )

                if not options or len(options) > 100:
                    continue

                selected_options = st.multiselect(
                    column.replace("_", " ").title(),
                    options,
                    key=f"dynamic_filter_category_{column}"
                )

                if selected_options:

                    filtered_df = filtered_df[
                        filtered_df[column].astype(str).isin(
                            selected_options
                        )
                    ]

    # ==========================================
    # SEARCH FILTER
    # ==========================================

    search_text = st.sidebar.text_input(
        "Search Dataset",
        placeholder="Enter text to search...",
        key="dynamic_filter_search"
    )

    if search_text.strip() and text_columns:

        search_mask = (
            filtered_df[text_columns]
            .astype(str)
            .apply(
                lambda column: column.str.contains(
                    search_text.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
            )
            .any(axis=1)
        )

        filtered_df = filtered_df[search_mask]

    # ==========================================
    # FILTER SUMMARY
    # ==========================================

    filtered_df = filtered_df.drop(
        columns=["_arrival_month_date"]
    )

    st.sidebar.divider()

    st.sidebar.caption(
        f"Showing {len(filtered_df):,} of {len(df):,} records"
    )

    return filtered_df
