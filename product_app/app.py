import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Best Cosmetic Products by Season")

# Data columns: Month (1-12), Product, Units_Sold
df = pd.read_csv("cosmetics_sales.csv")

seasons = {"Winter": [12, 1, 2], "Spring": [3, 4, 5],
           "Summer": [6, 7, 8], "Autumn": [9, 10, 11]}
season = st.selectbox("Choose a season", list(seasons))

# Average units sold per product in that season's months
avg = df[df["Month"].isin(seasons[season])].groupby("Product")["Units_Sold"].mean()
avg = avg.sort_values(ascending=False)

st.metric("Top product", avg.index[0], f"{avg.iloc[0]:.0f} units/month")
st.success(f"In {season}, focus on {avg.index[0]}, {avg.index[1]} and {avg.index[2]}.")
st.plotly_chart(px.bar(avg, title=f"Average monthly units in {season}"))

st.plotly_chart(px.line(df, x="Month", y="Units_Sold", color="Product",
                        markers=True, title="Sales across the year"))
st.dataframe(df)