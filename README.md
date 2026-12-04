# Grocery Stock Manager

A simple grocery stock management application built using Python and Streamlit.

This project helps a small grocery shopkeeper keep track of daily product stock in one place. It reads product details from a CSV file, including opening stock, quantity sold, and remaining stock.

The application displays all stock records in an easy-to-understand table. It also highlights products with 5 or fewer units remaining, so the shopkeeper can quickly identify items that may need restocking.

It shows the total quantity of products sold and provides an option to download the stock records.

The main aim of this project is to make daily stock checking easier and reduce the effort of manually checking every product.



## Shop details

- Shopkeeper: Jagdish Prashad Joshi
- Location: Sikar, Rajasthan
- Shop hours shared: around 7 AM to 11 PM
- Most sales happen in the afternoon.
- Daily-use products need more frequent restocking.

## Products in the sample table

Biscuits, bread, chips, matchsticks, kids snacks, chocolate, lollipops and coldrink.

## CSV fields

- `date` — date of the record
- `product` — product name
- `opening_stock` — quantity available at the start
- `sold` — quantity sold
- `closing_stock` — quantity remaining
- `notes` — short observation

The 12 rows in `data.csv` are practice examples, not actual measured shop sales.

## Run the project

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app/main.py
```

The app displays the table, highlights products with five or fewer units left, and lets you download the table.


