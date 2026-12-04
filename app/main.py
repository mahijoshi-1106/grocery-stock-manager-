import pandas as pd
import streamlit as st

st.set_page_config(page_title="Grocery Stock Manager", page_icon="🛒")
st.title("Grocery Stock Manager")
st.write("A simple way to keep an eye on daily grocery stock.")

file = st.file_uploader("Upload the stock CSV file", type=["csv"])

if file:
    df = pd.read_csv(file)
else:
    df = pd.read_csv("data.csv")

needed = {"date", "product", "opening_stock", "sold", "closing_stock", "notes"}
if not needed.issubset(df.columns):
    st.error("Please use the project CSV format.")
else:
    st.subheader("Daily stock record")
    st.dataframe(df, use_container_width=True)

    st.subheader("Products to check")
    low_stock = df[df["closing_stock"] <= 5]
    if low_stock.empty:
        st.success("No products have very low closing stock in this table.")
    else:
        st.dataframe(low_stock[["date", "product", "closing_stock", "notes"]], use_container_width=True)

    st.metric("Total items sold", int(df["sold"].sum()))
    st.download_button(
        "Download stock table",
        df.to_csv(index=False),
        "grocery_stock.csv",
        "text/csv"
    )
