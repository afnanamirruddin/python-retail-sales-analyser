# Retail sales analyser

[![tests](https://github.com/afnanamirruddin/python-retail-sales-analyser/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanamirruddin/python-retail-sales-analyser/actions/workflows/tests.yml)
[![Open bookstore_sales_tracker.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-retail-sales-analyser/blob/main/bookstore_sales_tracker.ipynb)
[![Open cafe_sales_analyser.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-retail-sales-analyser/blob/main/cafe_sales_analyser.ipynb)
[![Open daily_sales_report.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-retail-sales-analyser/blob/main/daily_sales_report.ipynb)

Three short sales reports for small campus shops. Each one shows a different way to hold and process data in Python: tuples with nested lists, parallel lists with user-defined functions, and a list loaded from a text file.

| Notebook | Shop | Python ideas |
|---|---|---|
| `bookstore_sales_tracker.ipynb` | bookstore, several days | tuples, list of lists, nested loops, tie-breaking |
| `cafe_sales_analyser.ipynb` | cafe, one day | parallel lists, functions with parameters and return values |
| `daily_sales_report.ipynb` | any shop, from `sales.txt` | reading a file, `sum`, `max`, `min`, number formatting |

## Bookstore sales tracker

Prices: Notebook RM5.00, Pen RM2.00, Folder RM3.50. The number of days must be at least 1. The best seller is the product with the highest quantity over all days; on a tie the earlier product in the tuple wins.

```text
=== CAMPUS BOOKSTORE SALES TRACKER ===
Enter number of days: 2
Day 1
Quantity sold for Notebook: 2
Quantity sold for Pen: 5
Quantity sold for Folder: 1
Day 2
Quantity sold for Notebook: 3
Quantity sold for Pen: 2
Quantity sold for Folder: 4
=== SALES SUMMARY ===
Day 1 sales: RM23.50
Day 2 sales: RM33.00
Overall revenue: RM56.50
Total units sold: 17
Best-selling product: Pen
```

Check: day 1 = 2 × 5.00 + 5 × 2.00 + 1 × 3.50 = RM23.50; day 2 = 3 × 5.00 + 2 × 2.00 + 4 × 3.50 = RM33.00; overall RM56.50. Units: 8 + 9 = 17. Pen has 7, Notebook 5, Folder 5, so Pen is the best seller.

## Cafe sales analyser

Prices: Iced Tea RM3.00, Coffee RM4.50, Milo RM4.00, Orange Juice RM5.00, Mineral Water RM2.00.

```text
=== CAMPUS CAFE SALES ANALYSER ===
Quantity sold for Iced Tea: 3
Quantity sold for Coffee: 2
Quantity sold for Milo: 4
Quantity sold for Orange Juice: 1
Quantity sold for Mineral Water: 5

=== DAILY SALES REPORT ===
Iced Tea       3    RM 9.00
Coffee         2    RM 9.00
Milo           4    RM 16.00
Orange Juice   1    RM 5.00
Mineral Water  5    RM 10.00
Total drinks sold: 15
Total revenue: RM 49.00
```

Check: 9.00 + 9.00 + 16.00 + 5.00 + 10.00 = RM49.00 from 3 + 2 + 4 + 1 + 5 = 15 drinks.

## Daily sales report

Reads `sales.txt` (one amount per line).

```text
========== DAILY SALES REPORT ==========

Sales List: [150, 200, 180, 250, 220]

Total Sales   : RM1,000.00
Average Sales : RM200.00
Highest Sales : RM250.00
Lowest Sales  : RM150.00
```

Check: 150 + 200 + 180 + 250 + 220 = 1,000, and 1,000 / 5 = 200.

## Test cases

| ID | Notebook | Input | Expected |
|---|---|---|---|
| RS-01 | bookstore | 2 days: 2, 5, 1 and 3, 2, 4 | RM23.50, RM33.00, overall RM56.50, 17 units, Pen |
| RS-02 | bookstore | 1 day: 3, 3, 0 | tie between Notebook and Pen: Notebook |
| RS-03 | bookstore | days 0, then 1 | asks again, then continues |
| RS-04 | bookstore | 1 day: 0, 0, 4 | Folder best, RM14.00 |
| RS-05 | cafe | 3, 2, 4, 1, 5 | 15 drinks, RM 49.00; Milo line RM 16.00 |
| RS-06 | cafe | all 0 | 0 drinks, RM 0.00 |
| RS-07 | daily report | `sales.txt` as shipped | total RM1,000.00, average RM200.00, highest RM250.00, lowest RM150.00 |
| RS-08 | daily report | 1500 and 2500 | total RM4,000.00 (thousands separator) |
| RS-09 | daily report | empty file | message, no crash |

## Limitations

- Non-numeric quantities raise `ValueError`; negative quantities are not rejected, matching the brief's assumption of valid input.
- `daily_sales_report` expects whole-ringgit amounts; a value like 150.50 raises `ValueError`.

## Run it

**In the browser:** click the Colab badge above, then run the code cell and answer the prompts.

**On your computer** (Python 3.8 or later):

```bash
pip install notebook
jupyter notebook bookstore_sales_tracker.ipynb
```

Open `bookstore_sales_tracker.ipynb` or `cafe_sales_analyser.ipynb` or `daily_sales_report.ipynb`, run the code cell and type your answers when asked.

`sales.txt` must sit in the same folder as the notebook. In Colab, upload it with the Files panel first.

## Tests

The tests run each notebook's code with scripted keyboard input and check what it prints.

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the same tests on every push.

## License

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.
