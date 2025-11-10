# Test Prompts for E-Commerce Analytics Agent

## ✅ Sales & Revenue Queries (Test the Fix)

### 1. Highest Selling Category
```
Which product category was the highest selling in the past 2 quarters?
```
**Expected Answer:** `electronics` (by revenue, delivered orders only)

### 2. Best Selling Products
```
What are the top 5 best selling products by revenue?
```
**Expected:** Should use SUM(price) and filter by delivered orders

### 3. Category Revenue Comparison
```
Show me the total revenue for each product category in the last quarter
```
**Expected:** Should filter by delivered orders and show revenue (SUM)

### 4. Sales Performance
```
Which category generated the most revenue last month?
```
**Expected:** Should use revenue metric, not order count

---

## 📊 Data Analysis Queries

### 5. Average Order Value
```
What is the average order value for items in the Electronics category?
```
**Expected:** Should calculate AVG of order totals

### 6. Customer Analysis
```
Show me the top 10 customers by total purchase amount
```
**Expected:** Should sum all purchases per customer

### 7. Order Status Distribution
```
What is the distribution of order statuses?
```
**Expected:** Should show count of each status

### 8. Geographic Analysis
```
Which state has the most orders?
```
**Expected:** Should count orders by customer state

---

## 📈 Time-Based Queries

### 9. Monthly Trends
```
Show me monthly sales trends for the past year
```
**Expected:** Should group by month and show revenue

### 10. Quarter Comparison
```
Compare sales between Q1 and Q2 of 2018
```
**Expected:** Should calculate revenue for each quarter

### 11. Year-over-Year
```
What was the total revenue in 2017 vs 2018?
```
**Expected:** Should compare annual totals

---

## 🎯 Specific Category Queries

### 12. Category Details
```
What is the average review score by product category?
```
**Expected:** Should join reviews and group by category

### 13. Category Performance
```
Which products in the Electronics category have the highest freight costs?
```
**Expected:** Should filter by category and sort by freight

### 14. Category Inventory
```
How many products are in each category?
```
**Expected:** Should count products per category

---

## 💰 Financial Queries

### 15. Total Revenue
```
What is the total revenue from all delivered orders?
```
**Expected:** Should sum price where status = 'delivered'

### 16. Payment Methods
```
What payment methods are most popular?
```
**Expected:** Should count orders by payment type

### 17. Average Price
```
What is the average price of products in the Furniture category?
```
**Expected:** Should calculate AVG of product prices

---

## 👥 Customer Queries

### 18. Customer Retention
```
What is the customer retention rate?
```
**Expected:** Should calculate repeat customers

### 19. Top Customers
```
Who are the top 5 customers by number of orders?
```
**Expected:** Should count orders per customer

### 20. Customer Location
```
Which city has the most customers?
```
**Expected:** Should count customers by city

---

## 🔍 Complex Queries

### 21. Multi-Metric Analysis
```
Show me product categories with their total revenue, order count, and average order value
```
**Expected:** Should calculate multiple metrics

### 22. Filtered Analysis
```
What is the total revenue from Electronics category in São Paulo state?
```
**Expected:** Should filter by category and state

### 23. Comparison Query
```
Compare the revenue of Electronics vs Computers category
```
**Expected:** Should show side-by-side comparison

### 24. Conditional Analysis
```
Which products have a review score above 4.5 and price below 100?
```
**Expected:** Should filter by both conditions

---

## ⚠️ Edge Cases & Validation

### 25. Empty Result Check
```
What products were sold in 2025?
```
**Expected:** Should return empty (data is 2017-2019)

### 26. Date Range Validation
```
Show me orders from the past 2 quarters
```
**Expected:** Should use MAX date from data, not current date

### 27. NULL Handling
```
What is the average review score? (including products without reviews)
```
**Expected:** Should handle NULL values properly

### 28. Aggregation Test
```
What is the total number of order items?
```
**Expected:** Should count all order_items

---

## 🧪 Specific Tests for the Fix

### 29. Verify Delivered Filter
```
What is the total revenue from all orders?
```
**Expected:** Should include ALL statuses (test without filter)

### 30. Verify Revenue Metric
```
Which category has the most sales?
```
**Expected:** Should use revenue (SUM), not order count

### 31. Combined Test
```
What is the highest selling category in the past 2 quarters?
```
**Expected:** Should be `electronics` (delivered orders, by revenue)

---

## 📝 How to Test

1. **Run the app**: `streamlit run app.py`
2. **Enable SQL View**: Check "Show SQL Queries" in sidebar
3. **Test each query**: Copy and paste queries one by one
4. **Verify SQL**: Check that generated SQL includes:
   - `WHERE order_status = 'delivered'` (for sales queries)
   - `ORDER BY SUM(oi.price) DESC` (for revenue queries)
   - `date((SELECT MAX(order_purchase_timestamp) FROM orders), '-6 months')` (for past 2 quarters)
5. **Check Results**: Verify the answer matches expected results

---

## 🎯 Priority Tests (Test These First)

1. **Query #1** - The original failing query
2. **Query #31** - Same query, different wording
3. **Query #2** - Another "best selling" query
4. **Query #15** - Revenue query to verify delivered filter
5. **Query #30** - "Most sales" to verify revenue metric

---

## ✅ Success Criteria

For sales/revenue queries, the SQL should:
- ✅ Include `WHERE o.order_status = 'delivered'`
- ✅ Use `SUM(oi.price)` for revenue calculations
- ✅ Use `ORDER BY SUM(oi.price) DESC` for highest selling
- ✅ Calculate quarters from MAX date in data, not current date

