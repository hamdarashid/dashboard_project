# Hotel Booking Analytics Dashboard

## 1. Project Overview

The Hotel Booking Analytics Dashboard is an interactive data visualization
project built using Python and Streamlit.

The project analyzes hotel booking information to explore booking trends,
customer behavior, room pricing, reservation patterns, and cancellations.

Users can interact with the dashboard using filters and explore different
visualizations to understand the dataset.

## 2. Dataset

**Dataset Name:** Hotel Booking Demand

**Source:** Kaggle

**Dataset Link:** https://www.kaggle.com/jessemostipak/hotel-booking-demand

**License:** CC BY 4.0 (Attribution 4.0 International)

The dataset contains booking information for City Hotels and Resort Hotels.
It includes details about booking dates, customer types, market segments,
room prices, lead times, special requests, and reservation statuses.

### Dataset Information

- Original records: 119,390
- Original columns: 32
- Cleaned records: 87,395
- Cleaned columns: 33

## 3. Data Cleaning and Preprocessing

The dataset was cleaned and prepared using Pandas.

The preprocessing included:

- Handling missing values.
- Removing duplicate records.
- Preparing date columns for analysis.
- Handling missing agent and company values using "Unknown".
- Creating an arrival_date column for time-based analysis.
- Preparing numerical and categorical columns for visualization.

The cleaned dataset contains no missing values or duplicate records.

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit

## 5. Dashboard Features

The dashboard includes interactive filters for:

- Hotel Type
- Arrival Date Range
- ADR Range
- Market Segment
- Customer Type
- Search Bookings
- Reset Filters

The dashboard also displays KPI cards, including total bookings,
cancellation rate, average ADR, average lead time, special requests,
and checked-out bookings.

All charts update according to the selected filters.

## 6. Data Visualizations

### Required Charts

1. Pie Chart – Hotel Type Distribution
2. Histogram – ADR Distribution
3. Line Chart – Monthly Booking Trends
4. Bar Chart – Bookings by Market Segment
5. Scatter Plot – Lead Time vs ADR
6. Box Plot – ADR by Hotel Type
7. Heatmap – Correlation Matrix
8. Area Chart – Monthly Booking Volume
9. Count Plot – Reservation Status by Hotel Type
10. Violin Plot – ADR by Customer Type

### Bonus Charts

1. Pair Plot – Relationships between numerical variables
2. Bubble Chart – Booking patterns by market segment and hotel type
3. Funnel Chart – Booking status progression

## 7. Installation

Clone or download the project folder.

Install the required dependencies:

pip install -r requirements.txt

## 8. Running the Dashboard

Open a terminal in the project directory and run:

streamlit run app.py

The dashboard will open in your web browser.

## 9. Project Structure

dashboard_project/
|
|-- data/
|   |-- hotel_bookings_cleaned.csv
|
|-- notebooks/
|   |-- Dashboard_Project.ipynb
|
|-- app.py
|-- charts.py
|-- filters.py
|-- requirements.txt
|-- README.md


## 10. Project Deliverables

- Complete project source code.
- Cleaned dataset.
- Exploratory Data Analysis notebook.
- Interactive Streamlit dashboard.
- Project documentation.
- Dashboard demonstration video.
