# Retail Sales Analysis & Market Trend Report

This project provides a comprehensive analysis of retail sales data to identify key performance indicators, customer behaviors, and regional trends.

## 📊 Business Insights & Market Trends
Market trends are dynamic and can shift based on several external and internal factors. Based on the analysis of the `retail_sales.csv` dataset, here are the key areas that change over time:

### 1. Consumer Purchasing Power
* **Trend:** Fluctuations in Average Order Value (AOV). 
* **Impact:** Economic shifts (inflation or wage growth) change how much a customer is willing to spend per transaction. Our data shows a high AOV (~$46k), suggesting a high-income or B2B customer base.

### 2. Seasonal Demand & Product Lifecycles
* **Trend:** Revenue spikes in specific categories like 'Toys' or 'Apparel'.
* **Impact:** Demand for certain products is cyclical. For instance, the massive surge in **Toys** during March indicates a seasonal trend or a specific market event that does not exist in February.

### 3. Channel & Regional Dominance
* **Trend:** The shift of revenue contribution between regions (e.g., the West region contributing 44% of total revenue).
* **Impact:** Changes in regional infrastructure, local competition, or population shifts can make one geographic area more profitable than others over time.

### 4. Price Sensitivity (Elasticity)
* **Trend:** Volume consistency across price ranges.
* **Impact:** As market trends lean toward "Premiumization," customers may become less sensitive to price increases if the perceived value is high, as seen in our **Price vs. Volume** analysis.

---

## 📈 Visualizations

### Monthly Revenue Trend
Shows the growth trajectory of the business across the first quarter.
![Monthly Revenue](monthly_revenue_bar.png)

### Weekly Sales Cycle
Identifies the peak days of the week for sales activity.
![Weekly Sales](weekly_sales_by_day.png)

### Regional Performance
A breakdown of which regions are driving the most value.
![Regional Share](regional_revenue_share.png)

### Category Trends
Tracks how different product groups gain or lose popularity over time.
![Category Trend](category_trend_over_time_cleaned.png)

---

## 🛠 Analysis Procedures
The analysis was performed using Python (Pandas & Matplotlib) and involved:
1.  **Data Cleaning:** Standardizing date formats and normalizing categorical strings.
2.  **KPI Calculation:** Determining Total Revenue, AOV, and Units Sold.
3.  **Trend Mapping:** Time-series analysis for monthly and weekly patterns.
4.  **Customer Profiling:** Identifying top-tier customers by revenue and volume.

---
*Report generated for Retail Data Analysis Project.*
