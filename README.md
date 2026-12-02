# 📊 Sales Dashboard Analytics

A complete **Sales Dashboard Analytics** project built using **Python, SQL, Excel, and Tableau** to analyze sales performance, profitability, customers, products, regions, and business targets.

The project transforms raw sales transaction data into meaningful business insights through **data cleaning, exploratory analysis, SQL queries, Excel analysis, and an interactive Tableau dashboard**.

---

## 📌 Project Overview

The Sales Dashboard Analytics project provides a centralized view of business performance and helps answer important questions such as:

* What are the total sales and profit?
* How are sales changing month by month?
* Which products generate the highest revenue?
* Which customers contribute the most revenue?
* Which regions perform the best?
* How does actual sales compare with targets?
* Which categories and segments are most profitable?
* Which areas have high sales but low profitability?

---

## 🎯 Project Objectives

* Clean and prepare raw sales data for analysis.
* Perform exploratory data analysis using Python and Excel.
* Analyze business performance using SQL.
* Create meaningful KPIs for sales and profitability.
* Identify high-performing products and customers.
* Analyze regional and category-level performance.
* Understand monthly, quarterly, and yearly sales trends.
* Build an interactive Tableau dashboard.
* Generate actionable business insights.

---

## 🛠️ Technologies Used

| Technology     | Purpose                                 |
| -------------- | --------------------------------------- |
| 🐍 **Python**  | Data cleaning and analysis              |
| 🐼 **Pandas**  | Data manipulation                       |
| 🔢 **NumPy**   | Numerical operations                    |
| 🗄️ **SQL**    | Business analysis and querying          |
| 📗 **Excel**   | Pivot tables and exploratory analysis   |
| 📊 **Tableau** | Interactive dashboard and visualization |

---

# 📁 Project Structure

```text
Sales Dashboard/
│
├── Dataset/
│   ├── Sales Dashboard.csv
│   └── Sales Dashboard Cleaned.csv
│
├── Python/
│   └── Sales_Dashboard.py
│
├── SQL/
│   └── Sales_Dashboard_SQL.sql
│
├── Tableau/
│   └── Sales Dashboard.twbx
│
├── Excel/
│   └── Sales Dashboard.xlsx
│
├── Images/
│   ├── Dashboard.png
│   ├── Sales Trends.png
│   ├── Products.png
│   └── Customers.png
│
└── README.md
```

---

# 🔄 Project Workflow

```text
Raw Sales Dataset
        ↓
Data Cleaning
        ↓
Exploratory Data Analysis
        ↓
Feature Engineering
        ↓
SQL Business Analysis
        ↓
Excel Analysis
        ↓
KPI Calculation
        ↓
Tableau Visualization
        ↓
Interactive Sales Dashboard
        ↓
Business Insights
```

---

# 📊 Dashboard Features

## 1. Sales Overview

The main dashboard provides an overall view of business performance.

### Key Metrics

* Total Revenue
* Total Profit
* Total Orders
* Total Quantity
* Profit Margin
* Average Order Value

### Filters

* Year
* Region
* Category
* Segment

---

## 2. Sales Trends

Analyzes sales performance across different time periods.

### Visualizations

* Monthly Sales Trend
* Monthly Profit Trend
* Yearly Sales Performance
* Quarterly Sales Performance
* Sales Growth Analysis

### Business Questions

* Which month has the highest sales?
* Which months have lower sales?
* Is sales performance improving year over year?
* Which quarter performs best?

---

## 3. Product Analysis

Analyzes product and category-level performance.

### Visualizations

* Top 10 Products by Sales
* Top 10 Products by Profit
* Sales by Category
* Profit by Category
* Product Quantity Analysis
* Category Profitability

### Business Questions

* Which products generate the most revenue?
* Which products generate the highest profit?
* Which categories perform best?
* Which products have high sales but low profit?

---

## 4. Customer Analysis

Analyzes customer purchasing behavior and contribution.

### Visualizations

* Top 5 Customers by Sales
* Top Customers by Profit
* Customer Sales by Segment
* Customer Order Analysis
* Customer Contribution to Revenue

### Business Questions

* Who are the highest-value customers?
* Which segment generates the most revenue?
* Which customers place the most orders?
* Which customers contribute the highest profit?

---

## 5. Regional Analysis

Analyzes sales and profitability across regions.

### Visualizations

* Sales by Region
* Profit by Region
* Regional Sales Comparison
* Regional Profit Margin
* Region-wise Order Analysis

### Business Questions

* Which region generates the highest revenue?
* Which region is the most profitable?
* Which regions require improvement?

---

## 6. Target Performance

Compares actual business performance against sales targets.

### Metrics

* Actual Sales
* Sales Target
* Target Achievement %
* Sales Variance
* Target Gap

### Formula

```text
Target Achievement % =
(Actual Sales / Sales Target) × 100
```

---

# 🐍 Python Data Cleaning

Python is used to prepare the raw dataset before SQL, Excel, and Tableau analysis.

### Data Processing Steps

```text
1. Load CSV dataset
2. Inspect dataset information
3. Check missing values
4. Remove duplicate records
5. Handle missing values
6. Convert data types
7. Create Year
8. Create Month
9. Create Month Number
10. Create Quarter
11. Create Weekday
12. Calculate Profit Margin
13. Detect sales outliers
14. Generate summary statistics
15. Calculate KPIs
16. Analyze sales by region
17. Analyze profit by region
18. Analyze sales by category
19. Analyze profit by category
20. Analyze sales by segment
21. Analyze monthly sales
22. Analyze monthly profit
23. Identify top products
24. Identify top customers
25. Export cleaned dataset
```

---

# 🧹 Data Cleaning

The cleaned dataset contains standardized fields such as:

```text
Order_ID
Order_Date
Region
Category
Segment
Quantity
Sales
Profit
Year
Month
Month_Number
Quarter
Weekday
Profit_Margin
```

The cleaned dataset is stored inside:

```text
Dataset/
```

---

# 🗄️ SQL Analysis

SQL is used to perform business-oriented analysis and extract important metrics.

## Overall Sales Performance

```sql
SELECT
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales;
```

## Sales by Region

```sql
SELECT
    Region,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;
```

## Sales by Category

```sql
SELECT
    Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;
```

## Monthly Sales

```sql
SELECT
    YEAR(Order_Date) AS Year,
    MONTH(Order_Date) AS Month,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY
    YEAR(Order_Date),
    MONTH(Order_Date)
ORDER BY
    Year,
    Month;
```

## Top Products

```sql
SELECT
    Product_Name,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;
```

---

# 📗 Excel Analysis

Excel is used for exploratory analysis and business reporting.

### Excel Features

* Pivot Tables
* Pivot Charts
* Conditional Formatting
* KPI calculations
* Sales summaries
* Category analysis
* Regional analysis
* Customer analysis
* Monthly trend analysis

The Excel workbook is available inside:

```text
Excel/
└── Sales Dashboard.xlsx
```

---

# 📈 Tableau Dashboard

The project includes an interactive **Tableau Sales Dashboard** designed with a professional orange business theme.

### Dashboard Layout

```text
┌─────────────────────────────────────────────────────────┐
│                    SALES DASHBOARD                      │
├─────────────────────────────────────────────────────────┤
│ Revenue │ Profit │ Orders │ Margin │ Avg Order Value   │
├──────────────────────────────┬──────────────────────────┤
│ Monthly Sales Trend           │ Sales by Region          │
├──────────────────────────────┼──────────────────────────┤
│ Sales by Category             │ Top 10 Products          │
├──────────────────────────────┼──────────────────────────┤
│ Sales by Segment              │ Top Customers            │
├──────────────────────────────┴──────────────────────────┤
│                    Profit Trend                         │
└─────────────────────────────────────────────────────────┘
```

---

# 🌐 Tableau Public

### 🔗 Live Dashboard

**View the interactive dashboard on Tableau Public:**

👉 **[Tableau Public Dashboard](https://public.tableau.com/views/SalesDashboard_17876468511570/Overview?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)**



### Tableau Public Features

* Interactive filters
* Sales KPI cards
* Monthly sales trends
* Profit analysis
* Regional analysis
* Category analysis
* Product ranking
* Customer analysis
* Segment analysis
* Interactive tooltips
* Dashboard navigation

---

# 🎨 Dashboard Theme

The dashboard uses a professional **orange business intelligence theme**.

| Element      | Color     |
| ------------ | --------- |
| Primary      | `#FF7A00` |
| Background   | `#FFFFFF` |
| Text         | `#222222` |
| Light Orange | `#FFB866` |

The orange theme provides strong visual contrast while keeping the dashboard clean and suitable for a professional portfolio.

---

# 📊 Key Performance Indicators

The dashboard calculates the following KPIs:

```text
Total Sales
Total Profit
Total Orders
Total Quantity
Average Order Value
Profit Margin
Target Achievement %
```

## Average Order Value

```text
Average Order Value =
Total Sales / Total Orders
```

## Profit Margin

```text
Profit Margin =
(Total Profit / Total Sales) × 100
```



# 📂 Dataset

The dataset contains sales transaction records used for:

* Sales analysis
* Product analysis
* Customer analysis
* Regional analysis
* Order analysis
* Profit analysis
* Target analysis
* Return analysis

The cleaned dataset is automatically generated by the Python data-cleaning script.

---

# 🚀 How to Run the Project

## Step 1 — Clone Repository

```bash
git clone https://github.com/your-username/sales-dashboard.git
```

```bash
cd sales-dashboard
```

---

## Step 2 — Install Python Libraries

```bash
pip install pandas numpy
```

---

## Step 3 — Run Python Script

From the project root:

```bash
python Python/Sales_Dashboard.py
```

Make sure the Python file is named:

```text
Sales_Dashboard.py
```

Using underscores instead of spaces makes the file easier to execute from the command line.

---

## Step 4 — Perform SQL Analysis

Open:

```text
SQL/Sales_Dashboard_SQL.sql
```

Run the queries using your preferred SQL database environment.

---

## Step 5 — Open Excel Analysis

Open:

```text
Excel/Sales Dashboard.xlsx
```

Explore the Pivot Tables, charts, KPIs, and analysis.

---

## Step 6 — Open Tableau Dashboard

Open:

```text
Tableau/Sales Dashboard.twbx
```

Alternatively, view the published version on **Tableau Public** using the link above.

---

# 💡 Business Insights

This project can help businesses identify:

### 🏆 High-Performing Products

Identify products contributing the most revenue and profit.

### 🌍 High-Performing Regions

Compare regional sales, orders, profit, and profitability.

### 👥 Customer Opportunities

Identify high-value customers and customer segments.

### 📈 Sales Trends

Understand monthly, quarterly, and yearly sales patterns.

### 💰 Profitability

Identify categories and products with strong sales but weak profit margins.

### 🎯 Target Performance

Measure whether actual sales are meeting business targets.

---

# 🔮 Future Improvements

Potential enhancements include:

* Customer RFM Analysis
* Customer Segmentation
* Sales Forecasting
* Machine Learning Sales Prediction
* Customer Churn Prediction
* Automated Tableau Refresh
* Power BI Version
* Automated Email Reports
* Real-Time Sales Dashboard
* Advanced Return Prediction
* Anomaly Detection
* Sales Recommendation System
* Executive Summary Dashboard

---

# 🧠 Skills Demonstrated

```text
Python
Pandas
NumPy
SQL
Excel
Tableau
Data Cleaning
Exploratory Data Analysis
Data Visualization
Business Intelligence
KPI Development
Dashboard Development
Business Analysis
Data Storytelling
```

---

# 👩‍💻 Author

## Vijayalakshmi R

**Project:** Sales Dashboard Analytics

This project demonstrates an end-to-end data analytics workflow, from **raw data → cleaning → analysis → visualization → business insights**.

---

# ⭐ Portfolio

If you find this project useful, consider giving the repository a ⭐ on GitHub.

You can also explore the interactive dashboard on **Tableau Public** and use the project as a portfolio demonstration of your data analytics and business intelligence skills.

---

## 📌 Project Summary

**Sales Dashboard Analytics** demonstrates how Python, SQL, Excel, and Tableau can be combined to transform raw sales data into an interactive business intelligence solution.

The project covers the complete analytics lifecycle:

```text
Data Collection
      ↓
Data Cleaning
      ↓
Data Transformation
      ↓
Exploratory Analysis
      ↓
SQL Business Analysis
      ↓
Excel Analysis
      ↓
KPI Development
      ↓
Tableau Dashboard
      ↓
Business Insights
```

**Tools:** Python • Pandas • NumPy • SQL • Excel • Tableau
**Domain:** Sales Analytics / Business Intelligence
**Dashboard:** Tableau Public
**Author:** Vijayalakshmi R
