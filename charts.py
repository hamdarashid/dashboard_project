
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ==========================================
# CHART THEME
# ==========================================

sns.set_theme(
    style="darkgrid",
    context="notebook",
    font_scale=1.0,
    rc={
        "figure.facecolor": "#0E1117",
        "axes.facecolor": "#161B22",
        "axes.edgecolor": "#3A414B",
        "axes.labelcolor": "#E6EDF3",
        "text.color": "#E6EDF3",
        "xtick.color": "#C9D1D9",
        "ytick.color": "#C9D1D9",
        "grid.color": "#3A414B",
        "grid.alpha": 0.35,
    }
)


# ==========================================
# COMMON HELPER FUNCTIONS
# ==========================================

def show_no_data_message():
    st.warning("No data available for the selected filters.")


def show_matplotlib_chart(fig):
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)



def get_monthly_data(df):

    data = df.copy()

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

    data["arrival_month"] = pd.to_datetime(
        {
            "year": data["arrival_date_year"],
            "month": data["arrival_date_month"].map(month_order),
            "day": 1
        },
        errors="coerce"
    )

    data = data.dropna(subset=["arrival_month"])

    data["arrival_month"] = (
        data["arrival_month"].dt.strftime("%Y-%m")
    )

    return data



# ==========================================
# TAB 1: OVERVIEW
# ==========================================

def show_overview_charts(df):

    st.subheader("Hotel Type Distribution")

    if df.empty:
        show_no_data_message()
        return

    fig, ax = plt.subplots(figsize=(8, 5))

    hotel_counts = df["hotel"].value_counts()

    ax.pie(
        hotel_counts,
        labels=hotel_counts.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=sns.color_palette("Set2"),
        textprops={"color": "#E6EDF3"}
    )

    ax.set_title("Distribution of Hotel Types")

    show_matplotlib_chart(fig)


# ==========================================
# TAB 2: BOOKING TRENDS
# ==========================================

def show_booking_trends(df):

    st.subheader("Monthly Booking Trends")

    if df.empty:
        show_no_data_message()
        return

    monthly_df = get_monthly_data(df)

    if monthly_df.empty:
        show_no_data_message()
        return

    # Chart 3: Monthly Booking Trends

    monthly_counts = (
        monthly_df.groupby(
            ["arrival_month", "hotel"]
        )
        .size()
        .reset_index(name="bookings")
    )

    fig, ax = plt.subplots(figsize=(12, 5))

    sns.lineplot(
        data=monthly_counts,
        x="arrival_month",
        y="bookings",
        hue="hotel",
        marker="o",
        ax=ax
    )

    ax.set_title("Monthly Bookings by Hotel Type")
    ax.set_xlabel("Month")
    ax.set_ylabel("Number of Bookings")
    ax.tick_params(axis="x", rotation=45)

    show_matplotlib_chart(fig)

    # Chart 8: Monthly Booking Volume (Area Chart)

    st.subheader("Monthly Booking Volume")

    total_monthly = (
        monthly_df.groupby("arrival_month")
        .size()
        .reset_index(name="bookings")
    )

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.fill_between(
        total_monthly["arrival_month"],
        total_monthly["bookings"],
        alpha=0.4
    )

    ax.plot(
        total_monthly["arrival_month"],
        total_monthly["bookings"],
        marker="o"
    )

    ax.set_title("Monthly Booking Volume")
    ax.set_xlabel("Month")
    ax.set_ylabel("Number of Bookings")
    ax.tick_params(axis="x", rotation=45)

    show_matplotlib_chart(fig)


# ==========================================
# TAB 3: CUSTOMER INSIGHTS
# ==========================================

def show_customer_insights(df):

    if df.empty:
        show_no_data_message()
        return

    # Chart 4: Bookings by Market Segment

    st.subheader("Bookings by Market Segment")

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.countplot(
        data=df,
        x="market_segment",
        order=df["market_segment"].value_counts().index,
        palette="Set2",
        ax=ax
    )

    ax.set_title("Bookings by Market Segment")
    ax.set_xlabel("Market Segment")
    ax.set_ylabel("Number of Bookings")
    ax.tick_params(axis="x", rotation=35)

    show_matplotlib_chart(fig)

    # Chart 10: ADR by Customer Type (Violin Plot)

    st.subheader("ADR Distribution by Customer Type")

    violin_df = df[
        ["customer_type", "adr"]
    ].dropna().copy()

    violin_df = violin_df[
        violin_df["adr"] <= 300
    ]

    valid_types = (
        violin_df["customer_type"]
        .value_counts()
    )

    valid_types = valid_types[
        valid_types >= 5
    ].index

    violin_df = violin_df[
        violin_df["customer_type"].isin(valid_types)
    ]

    if violin_df.empty:
        st.info("Not enough data for the customer type violin plot.")
    else:
        fig, ax = plt.subplots(figsize=(10, 5))

        sns.violinplot(
            data=violin_df,
            x="customer_type",
            y="adr",
            hue="customer_type",
            palette="Set2",
            inner="quart",
            cut=0,
            legend=False,
            ax=ax
        )

        ax.set_title("ADR by Customer Type")
        ax.set_xlabel("Customer Type")
        ax.set_ylabel("Average Daily Rate (ADR)")

        show_matplotlib_chart(fig)


# ==========================================
# TAB 4: REVENUE ANALYSIS
# ==========================================

def show_revenue_analysis(df):

    if df.empty:
        show_no_data_message()
        return

    # Chart 2: ADR Distribution

    # Chart 2: ADR Distribution
    st.subheader("ADR Distribution")

    # Exclude extreme ADR outliers
    adr_df = df[df["adr"].between(0, 300)]

    fig, ax = plt.subplots(figsize=(11, 6))

    sns.histplot(
        data=adr_df,
        x="adr",
        bins=40,
        kde=True,
        color="steelblue",
        edgecolor="white",
        ax=ax
        )

    ax.set_title(
    "Distribution of Average Daily Rate (ADR)",
    fontsize=16
    )

    ax.set_xlabel("Average Daily Rate", fontsize=12)
    ax.set_ylabel("Number of Bookings", fontsize=12)

    ax.set_xlim(0, 300)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)

    fig.tight_layout()

    show_matplotlib_chart(fig)
    plt.close(fig))

    # Chart 6: ADR by Hotel Type (Box Plot)

    st.subheader("ADR by Hotel Type")

    box_df = df[
        ["hotel", "adr"]
    ].dropna().copy()

    box_df = box_df[
        box_df["adr"] <= 300
    ]

    if box_df.empty:
        st.info("No data available for the ADR box plot.")
    else:
        fig, ax = plt.subplots(figsize=(9, 5))

        sns.boxplot(
            data=box_df,
            x="hotel",
            y="adr",
            hue="hotel",
            palette="Set2",
            legend=False,
            ax=ax
        )

        ax.set_title("ADR Comparison by Hotel Type")
        ax.set_xlabel("Hotel Type")
        ax.set_ylabel("Average Daily Rate (ADR)")

        show_matplotlib_chart(fig)


# ==========================================
# TAB 5: RESERVATION ANALYSIS
# ==========================================

def show_reservation_analysis(df):

    if df.empty:
        show_no_data_message()
        return

    # Chart 5: Lead Time vs ADR (Scatter Plot)

    st.subheader("Lead Time vs ADR")

    scatter_df = df[
    ["lead_time", "adr", "hotel"]
].dropna()

    if len(scatter_df) > 5000:
        scatter_df = scatter_df.sample(
            n=5000,
            random_state=42
        )

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.scatterplot(
        data=scatter_df,
        x="lead_time",
        y="adr",
        alpha=0.5,
        hue="hotel",
        palette={
        "City Hotel": "#36A2EB",
        "Resort Hotel": "#FF6384"
    },
        ax=ax
    )
    ax.legend(title="Hotel Type")
    ax.set_title("Relationship Between Lead Time and ADR")
    ax.set_xlabel("Lead Time (Days)")
    ax.set_ylabel("Average Daily Rate (ADR)")

    show_matplotlib_chart(fig)

    # Chart 7: Correlation Heatmap

    st.subheader("Correlation Heatmap")

    numeric_df = df.select_dtypes(
    include=["number"]
).drop(
    columns=["booking_id"],
    errors="ignore"
)

    if numeric_df.shape[1] < 2:
        st.info("Not enough numerical columns for a correlation heatmap.")
    else:
        correlation = numeric_df.corr()

        fig, ax = plt.subplots(figsize=(12, 8))

        sns.heatmap(
            correlation,
            annot=True,
            cmap="coolwarm",
            fmt=".2f",
            linewidths=0.5,
            ax=ax
        )

        ax.set_title("Correlation Between Numerical Variables")

        show_matplotlib_chart(fig)

    # Chart 9: Reservation Status by Hotel Type

    st.subheader("Reservation Status by Hotel Type")

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.countplot(
        data=df,
        x="reservation_status",
        hue="hotel",
        palette="Set2",
        ax=ax
    )

    ax.set_title("Reservation Status by Hotel Type")
    ax.set_xlabel("Reservation Status")
    ax.set_ylabel("Number of Bookings")

    show_matplotlib_chart(fig)

# ==========================================
# GENERIC CHART HELPERS
# ==========================================

def get_generic_columns(df):

    numeric_columns = df.select_dtypes(
        include=["number"]
    ).columns.tolist()

    categorical_columns = [
        col for col in df.columns
        if (
            df[col].dtype == "object"
            or isinstance(df[col].dtype, pd.CategoricalDtype)
        )
        and df[col].nunique(dropna=True) <= 100
    ]

    date_columns = [
        col for col in df.columns
        if pd.api.types.is_datetime64_any_dtype(df[col])
    ]

    return numeric_columns, categorical_columns, date_columns


def show_generic_overview(df):

    st.info("Showing general dataset visualizations.")

    numeric, categorical, dates = get_generic_columns(df)

    if categorical:
        column = categorical[0]
        counts = df[column].value_counts().head(15)

        fig, ax = plt.subplots(figsize=(10, 5))
        sns.barplot(
            x=counts.index.astype(str),
            y=counts.values,
            ax=ax,
            color="#36A2EB"
        )

        ax.set_title(f"Distribution of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Records")
        ax.tick_params(axis="x", rotation=35)

        show_matplotlib_chart(fig)

    elif numeric:
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.histplot(df[numeric[0]].dropna(), bins=30, kde=True, ax=ax)

        ax.set_title(f"Distribution of {numeric[0]}")
        ax.set_xlabel(numeric[0])
        ax.set_ylabel("Frequency")

        show_matplotlib_chart(fig)

    else:
        st.info("No suitable columns available for an overview chart.")


def show_generic_trends(df):

    st.info("Showing trends using the available dataset columns.")

    numeric, categorical, dates = get_generic_columns(df)

    if dates:
        date_column = dates[0]

        trend_data = df.dropna(subset=[date_column]).copy()

        trend_data["period"] = (
            trend_data[date_column].dt.to_period("M").astype(str)
        )

        counts = (
            trend_data.groupby("period")
            .size()
            .reset_index(name="records")
        )

        if not counts.empty:
            fig, ax = plt.subplots(figsize=(12, 5))

            sns.lineplot(
                data=counts,
                x="period",
                y="records",
                marker="o",
                ax=ax
            )

            ax.set_title(f"Records Over Time ({date_column})")
            ax.set_xlabel("Month")
            ax.set_ylabel("Number of Records")
            ax.tick_params(axis="x", rotation=45)

            show_matplotlib_chart(fig)

    elif categorical:
        counts = df[categorical[0]].value_counts().head(15)

        fig, ax = plt.subplots(figsize=(10, 5))
        sns.barplot(
            x=counts.index.astype(str),
            y=counts.values,
            ax=ax,
            color="#36A2EB"
        )

        ax.set_title(f"Records by {categorical[0]}")
        ax.set_xlabel(categorical[0])
        ax.set_ylabel("Records")
        ax.tick_params(axis="x", rotation=35)

        show_matplotlib_chart(fig)

    else:
        st.info("No suitable date or category column is available.")


def show_generic_customer_insights(df):

    st.info("Showing general categorical insights.")

    numeric, categorical, dates = get_generic_columns(df)

    if categorical:
        column = categorical[0]
        counts = df[column].value_counts().head(15)

        fig, ax = plt.subplots(figsize=(10, 5))
        sns.barplot(
            x=counts.index.astype(str),
            y=counts.values,
            ax=ax,
            color="#36A2EB"
        )

        ax.set_title(f"Records by {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Number of Records")
        ax.tick_params(axis="x", rotation=35)

        show_matplotlib_chart(fig)

    if numeric and categorical:
        category = categorical[0]
        value = numeric[0]

        plot_df = df[[category, value]].dropna().copy()
        top_categories = plot_df[category].value_counts().head(10).index
        plot_df = plot_df[plot_df[category].isin(top_categories)]

        if not plot_df.empty:
            fig, ax = plt.subplots(figsize=(10, 5))

            sns.boxplot(
                data=plot_df,
                x=category,
                y=value,
                ax=ax
            )

            ax.set_title(f"{value} by {category}")
            ax.tick_params(axis="x", rotation=35)

            show_matplotlib_chart(fig)

    elif not categorical:
        st.info("No suitable categorical column is available.")


def show_generic_revenue_analysis(df):

    st.info("Showing numerical data analysis.")

    numeric, categorical, dates = get_generic_columns(df)

    if numeric:
        column = numeric[0]

        fig, ax = plt.subplots(figsize=(10, 5))
        sns.histplot(
            df[column].dropna(),
            bins=30,
            kde=True,
            ax=ax
        )

        ax.set_title(f"Distribution of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")

        show_matplotlib_chart(fig)

    if len(numeric) >= 2:
        fig, ax = plt.subplots(figsize=(10, 5))

        sns.boxplot(
            data=df[numeric[:5]],
            ax=ax
        )

        ax.set_title("Comparison of Numerical Variables")
        ax.tick_params(axis="x", rotation=35)

        show_matplotlib_chart(fig)

    elif not numeric:
        st.info("No numerical columns are available for analysis.")


def show_generic_reservation_analysis(df):

    st.info("Showing general relationships between dataset variables.")

    numeric, categorical, dates = get_generic_columns(df)

    if len(numeric) >= 2:

        scatter_df = df[numeric[:2]].dropna()

        if len(scatter_df) > 5000:
            scatter_df = scatter_df.sample(
                n=5000,
                random_state=42
            )

        fig, ax = plt.subplots(figsize=(10, 5))

        sns.scatterplot(
            data=scatter_df,
            x=numeric[0],
            y=numeric[1],
            alpha=0.5,
            ax=ax
        )

        ax.set_title(f"{numeric[0]} vs {numeric[1]}")

        show_matplotlib_chart(fig)

        correlation = df[numeric].corr()

        fig, ax = plt.subplots(figsize=(12, 8))

        sns.heatmap(
            correlation,
            annot=True,
            cmap="coolwarm",
            fmt=".2f",
            ax=ax
        )

        ax.set_title("Correlation Heatmap")

        show_matplotlib_chart(fig)

    else:
        st.info("At least two numerical columns are needed for these charts.")


# ==========================================
# BONUS TAB: BONUS ANALYSIS
# ==========================================

def show_bonus_charts(df):

    st.header("Bonus Analysis")
    st.write(
        "Additional visualizations exploring relationships, "
        "booking patterns, and reservation progression."
    )

    if df.empty:
        show_no_data_message()
        return

    # ======================================
    # BONUS CHART 1: PAIR PLOT
    # ======================================

    st.subheader("1. Pair Plot - Numerical Relationships")

    pair_columns = [
        "lead_time",
        "adr",
        "stays_in_week_nights",
        "stays_in_weekend_nights"
    ]

    pair_columns = [
        col for col in pair_columns
        if col in df.columns
    ]

    if len(pair_columns) < 2:
        st.info("Not enough numerical columns for the pair plot.")
    else:
        pair_df = df[
            pair_columns + (
                ["hotel"] if "hotel" in df.columns else []
            )
        ].dropna()

        # Limit observations to keep rendering fast
        if len(pair_df) > 1000:
            pair_df = pair_df.sample(
                n=1000,
                random_state=42
            )

        if len(pair_df) < 2:
            st.info("Not enough records for the pair plot.")
        else:
            pair_grid = sns.pairplot(
                pair_df,
                hue="hotel" if "hotel" in pair_df.columns else None,
                diag_kind="hist",
                corner=True,
                plot_kws={"alpha": 0.5, "s": 15}
            )

            pair_grid.figure.suptitle(
                "Relationships Between Numerical Booking Features",
                y=1.02
            )

            st.pyplot(
                pair_grid.figure,
                use_container_width=True
            )

            plt.close(pair_grid.figure)

    st.divider()

    # ======================================
    # BONUS CHART 2: BUBBLE CHART
    # ======================================

    st.subheader("2. Bubble Chart - Market Segment Analysis")

    required_columns = [
        "market_segment",
        "hotel",
        "adr",
        "lead_time",
        "total_of_special_requests"
    ]

    if all(col in df.columns for col in required_columns):

        bubble_data = (
            df.groupby(
                ["market_segment", "hotel"],
                as_index=False
            )
            .agg(
                bookings=("market_segment", "size"),
                average_adr=("adr", "mean"),
                average_lead_time=("lead_time", "mean"),
                special_requests=(
                    "total_of_special_requests", "sum"
                )
            )
        )

        fig, ax = plt.subplots(figsize=(12, 6))

        sns.scatterplot(
            data=bubble_data,
            x="average_lead_time",
            y="average_adr",
            size="bookings",
            hue="hotel",
            sizes=(100, 1500),
            alpha=0.65,
            ax=ax
        )

        for _, row in bubble_data.iterrows():
            ax.annotate(
                row["market_segment"],
                (
                    row["average_lead_time"],
                    row["average_adr"]
                ),
                fontsize=8,
                xytext=(5, 5),
                textcoords="offset points"
            )

        ax.set_title(
            "Market Segment Analysis: ADR vs Lead Time"
        )
        ax.set_xlabel("Average Lead Time (Days)")
        ax.set_ylabel("Average Daily Rate (ADR)")

        ax.legend(
            title="Hotel Type and Bookings",
            bbox_to_anchor=(1.02, 1),
            loc="upper left"
        )

        show_matplotlib_chart(fig)

    else:
        st.info("Required columns for the bubble chart are unavailable.")

    st.divider()

    # ======================================
    # BONUS CHART 3: FUNNEL CHART
    # ======================================

    st.subheader("3. Funnel Chart - Booking Progression")

    if "is_canceled" in df.columns and "reservation_status" in df.columns:

        total_bookings = len(df)

        not_canceled = (
            df["is_canceled"] == 0
        ).sum()

        checked_out = (
            df["reservation_status"] == "Check-Out"
        ).sum()

        funnel_data = pd.DataFrame({
            "stage": [
                "Total Bookings",
                "Not Canceled",
                "Checked-Out Bookings"
            ],
            "bookings": [
                total_bookings,
                not_canceled,
                checked_out
            ]
        })

        fig, ax = plt.subplots(figsize=(10, 5))

        bars = ax.barh(
            funnel_data["stage"],
            funnel_data["bookings"],
            color=sns.color_palette(
                "Blues",
                n_colors=3
            )
        )

        ax.invert_yaxis()

        ax.set_title("Booking Progression Funnel")
        ax.set_xlabel("Number of Bookings")
        ax.set_ylabel("Booking Stage")

        for bar in bars:
            width = bar.get_width()

            ax.text(
                width,
                bar.get_y() + bar.get_height() / 2,
                f" {int(width):,}",
                va="center"
            )

        show_matplotlib_chart(fig)

    else:
        st.info("Required columns for the funnel chart are unavailable.")
