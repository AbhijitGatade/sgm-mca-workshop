# E-Commerce Data Analysis – MCA Practical

**Dataset:** `ecommerce_orders_dataset.csv` — 600 synthetic order records.

## Setup
```bash
pip install pandas matplotlib seaborn
```
Keep the CSV and Python script in the same folder, then run:
```bash
python ecommerce_analysis_solutions.py
```

## Practical questions
1. Load the CSV. Display the first five rows, shape, columns and data types. *(Pandas)*
2. Find missing values and duplicate OrderIDs. *(Pandas)*
3. Calculate total order records, unique customers, units sold and net revenue. Exclude cancelled orders from sales. *(Pandas)*
4. Calculate category-wise net revenue and visualize it with a bar chart. *(Pandas + Seaborn)*
5. Find the top 10 products by quantity sold and visualize the result. *(Pandas + Seaborn)*
6. Calculate monthly net revenue and plot its trend. *(Pandas + Matplotlib/Seaborn)*
7. Compare order count and net revenue by payment method. *(Pandas + Seaborn)*
8. Find the top cities by net revenue and visualize them. *(Pandas + Seaborn)*
9. Analyze order-status distribution using a count plot. *(Pandas + Seaborn)*
10. Explore relationships between unit price, quantity, discount and net revenue using a scatter plot and correlation heatmap. *(Pandas + Seaborn)*

## Revenue calculation
- `GrossAmount = Quantity * UnitPrice`
- `DiscountAmount = GrossAmount * DiscountPct / 100`
- `NetRevenue = GrossAmount - DiscountAmount`

**Classroom assumption:** Cancelled orders are excluded from sales calculations. Returned orders are retained because this sample dataset does not contain refund amounts. In a real business analysis, account for refunds, taxes, shipping charges and settlement rules.

All records are synthetic and intended for classroom practice, not real business reporting.
