import os

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Zomato Dashboard", layout="wide")

# Load and clean the data
@st.cache_data
def load_data(source):
    df = pd.read_csv(source)
    df = df.drop_duplicates(subset="Restaurant ID")
    for col in ["Aggregate Rating", "Votes", "Average Cost for Two"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.dropna()

CSV = "zomato_restaurant_practice (3).csv"
source = CSV if os.path.exists(CSV) else st.file_uploader("Upload the restaurant CSV", type="csv")
if source is None:
    st.stop()
df = load_data(source)

# Filters
st.sidebar.header("Filters")
cities = st.sidebar.multiselect("City", sorted(df["City"].unique()))
cuisines = st.sidebar.multiselect("Cuisine", sorted(df["Cuisines"].unique()))
delivery = st.sidebar.selectbox("Online delivery", ["All", "Yes", "No"])
booking = st.sidebar.selectbox("Table booking", ["All", "Yes", "No"])
rating = st.sidebar.slider("Rating", 0.0, 5.0, (0.0, 5.0), 0.1)

data = df[df["Aggregate Rating"].between(*rating)]
if cities:
    data = data[data["City"].isin(cities)]
if cuisines:
    data = data[data["Cuisines"].isin(cuisines)]
if delivery != "All":
    data = data[data["Online Delivery"] == delivery]
if booking != "All":
    data = data[data["Table Booking"] == booking]

st.title("Zomato Restaurant Performance Dashboard")
if data.empty:
    st.warning("No restaurants match these filters.")
    st.stop()

# KPIs
k1, k2, k3, k4 = st.columns(4)
k1.metric("Restaurants", len(data))
k2.metric("Average rating", f"{data['Aggregate Rating'].mean():.2f}")
k3.metric("Total votes", f"{data['Votes'].sum():,}")
k4.metric("Avg cost for two", f"₹{data['Average Cost for Two'].mean():.0f}")

# Charts
left, right = st.columns(2)

count = data["City"].value_counts().reset_index()
left.plotly_chart(px.bar(count, x="City", y="count", title="Restaurants by city"))

cuisine = data.groupby("Cuisines", as_index=False)["Aggregate Rating"].mean()
cuisine = cuisine.sort_values("Aggregate Rating")
right.plotly_chart(px.bar(cuisine, x="Aggregate Rating", y="Cuisines",
                          orientation="h", title="Average rating by cuisine"))

left.plotly_chart(px.scatter(data, x="Average Cost for Two", y="Aggregate Rating",
                             hover_name="Restaurant Name", title="Cost vs rating"))

right.plotly_chart(px.pie(data, names="Online Delivery", title="Online delivery share"))

# Table and download
st.subheader("Restaurant details")
st.dataframe(data.sort_values(["Aggregate Rating", "Votes"], ascending=False), hide_index=True)
st.download_button("Download filtered data", data.to_csv(index=False), "filtered.csv")
