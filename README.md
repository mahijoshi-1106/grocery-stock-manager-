# Grocery Stock Manager

A small Python and Streamlit project for viewing daily grocery stock.

## Shop details

- Shopkeeper: Jagdish Prashad Joshi
- Location: Sikar, Rajasthan
- Shop hours shared: around 7 AM to 11 PM
- Most sales happen in the afternoon.
- Daily-use products need more frequent restocking.

## Products in the sample table

Biscuits, bread, chips, matchsticks, kids snacks, chocolate, lollipops and wine.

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


