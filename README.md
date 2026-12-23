# Recommendation Engine

A simple product recommendation system built with Python and Streamlit. It shows what customers who bought a product also bought, using a bar chart to rank the strongest recommendations.

## Features
- Select a product from 12 categories: phone, laptop, shoes, rice, TV, wig, bag, perfume, watch, skincare, headphones, and gaming console
- See the top 4 recommended products in a table
- Visualize how often each product was bought together using a Plotly bar chart

## How It Works
Recommendations are stored in a Python dictionary. Each product maps to related products with a count of how many times they were bought together. Pandas turns this into a table, and Plotly draws the chart.

Example: customers who bought a phone also bought a case (18 times), charger (15), screen guard (14), and earpiece (12).

## Tech Stack
- Python
- Streamlit
- Pandas
- Plotly

