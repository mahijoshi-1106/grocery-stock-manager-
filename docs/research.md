# Research Notes

## Problem in five lines

1. I visited a grocery shop in Sikar, Rajasthan, on 4 December 2026.
2. The shop is owned by Jagdish Prashad Joshi, who manages the shop.
3. The shop operates from around 7 AM to 11 PM, and most sales happen in the afternoon.
4. Everyday products like biscuits, bread, chips and snacks need regular stock checking because they sell frequently.
5. I decided to build a simple grocery stock manager to help the shopkeeper track available stock and identify products that need restocking.

## Existing Solution 1 — Checking Shelves Manually

- **What it does:** The shopkeeper checks the shelves to see which products are available and which are running low.
- **Why it may not be enough:** When there are many products in the shop, checking everything manually can take time. It may also be difficult to remember how much stock was sold or how much is left.

## Existing Solution 2 — Inventory Management Software

- **Example:** [Square for Retail – Inventory Management](https://squareup.com/us/en/point-of-sale/retail/features/inventory-management)
- **What it does:** It helps retailers manage product records, monitor stock levels and identify products that need restocking.
- **Why a simpler option may suit this shop:** A complete inventory system may require setup and regular data entry. A small CSV-based application can be a simpler starting point for a local grocery shop.

## Sources

### Source 1 — Square for Retail: Inventory Management

Link: https://squareup.com/us/en/point-of-sale/retail/features/inventory-management

- The page explains how retailers can manage their product inventory.
- It describes features for tracking stock and identifying products that are running low.
- This helped me understand how a low-stock alert could be useful in my project.

### Source 2 — Measuring the Effects of Automatic Replenishment on Product Availability in Retail Stores (2021)

Link: https://www.mdpi.com/2071-1050/13/3/1391

- This research discusses automatic replenishment and product availability in retail stores.
- It studies how replenishment methods can affect the availability of products.
- It is related to my project because my application aims to help identify products with low remaining stock.

## Project Idea

I decided to build a Smart Grocery Stock Manager using Python and Streamlit.

The application reads grocery stock information from a CSV file. The file contains the date, product name, opening stock, quantity sold and closing stock.

The application displays the stock records in a table and highlights products with a closing stock of 5 or fewer units. It also shows the total quantity sold and allows the user to download the displayed records.

The aim is to make daily stock checking easier and help the shopkeeper identify products that may need restocking.

## Limitations

- The application depends on the information entered in the CSV file.
- It does not automatically record sales.
- The low-stock alert uses a fixed threshold of 5 units.
- The shopkeeper still has to decide how much stock to order.