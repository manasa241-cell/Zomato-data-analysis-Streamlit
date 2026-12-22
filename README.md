# 🍽️ Zomato Restaurant Performance Dashboard

An interactive dashboard built with Python, Streamlit and Plotly that analyses 300 restaurants across 10 Indian cities.

## Features
- KPI cards: restaurant count, average rating, total votes, average cost for two
- Filters: city, cuisine, rating range, online delivery, table booking
- Charts: restaurants by city, average rating by city and cuisine, cost vs rating, delivery share, rating by service, votes by city and cuisine, rating distribution, top 10 by votes
- Data table with a download button for the filtered data

## Tech stack
Python, Streamlit, Pandas, Plotly

## Dataset
`zomato.csv`: 300 restaurants with city, cuisine, rating, votes, average cost for two, online delivery and table booking. It has no sales or date columns, so the analysis focuses on ratings, votes and cost.

## Data cleaning
- Removed duplicate restaurant IDs
- Converted rating, votes and cost to numbers
- Dropped incomplete rows (this dataset had none)

## How to run
1. Install the libraries: `pip install -r requirements.txt`
2. Start the app: `streamlit run app.py`
3. Upload the CSV if the app asks for it

## Key insights
- Pune and Bangalore have the highest average ratings, and Jaipur the lowest
- Cost has practically no relationship with rating
- About 57% of restaurants offer online delivery

## Screenshot
![Dashboard](<img width="1011" height="746" alt="Screenshot 2026-12-22 120415" src="https://github.com/user-attachments/assets/9e31631f-5989-4125-98fb-51fb0c13c993" />

)

## Author
[Manasa] | [www.linkedin.com/in/manasa-m-595b01329]
