# Reflection

## What I got wrong at the start

- At first, I thought the main problem was just checking how many products were left in the shop. After the conversation, I understood that the time of sales also matters because most customers come in the afternoon.
- I initially thought I needed a complicated demand-prediction model. But I did not have enough product-wise sales history to make a useful prediction.
- I also planned to include many details in the dataset, such as product cost, selling price and supplier information. For this first version, those fields were not necessary. A few simple stock fields were enough to demonstrate the idea.

## What I would cut

- Extra settings and complicated forecasting methods that a small grocery shop may not need at the beginning.
- Fields like unit cost, selling price and supplier lead time from the first version of the dataset. I kept the table simple with date, product, opening stock, sold quantity, closing stock and notes.
- A complicated prediction model. I used a simple low-stock check instead, because it is easier to understand and explain.

## Where AI helped

- Finding and organising information about inventory management solutions.
- Helping me understand how stock tracking and low-stock alerts work.
- Turning the project idea into a small Python application.
- Helping create a simple CSV format and test whether the application can read it.
- Organising the research notes and explaining the limitations of the project.

## Where AI wasted time

- The first approach included more columns and calculations than I needed for this small project.
- Some suggestions were based on having a large amount of past sales data, which I did not have.
- I had to simplify the application and explain the exact fields I wanted before the result matched the project.
- A more advanced forecasting model would have made the project look complicated without making its results more reliable.

## What I would do next

- Collect actual daily sales and stock information for more products over a few weeks.
- Ask the shopkeeper which products run out most often and how frequently he restocks them.
- Use the collected records to improve the low-stock rule and check whether the suggestions are useful.