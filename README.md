#  Online Retail Data Analysis

# CodeAlpha Data Analytics Internship
**Task 2 — Exploratory Data Analysis (EDA)**
**Task 3 — Data Visualization**

---

##  About the Project
This project analyzes transaction data from a UK-based online retailer to uncover sales trends, top-performing products, customer behavior, and revenue patterns. It covers two CodeAlpha internship tasks — EDA and Data Visualization — combined in a single script, since exploring data and visualizing it naturally go hand in hand.

##  Dataset
- **Source:** [Online Retail Dataset (Kaggle/UCI)](https://www.kaggle.com/datasets/ulrikthygepedersen/online-retail-dataset)
- **Description:** Transactions from a UK-based, non-store online retailer between December 2010 and December 2011.
- **Size:** ~540,000 rows, 8 columns

## Tools & Libraries
- Python
- Pandas
- Matplotlib
- Seaborn

## 🧹 Data Cleaning
- Converted `InvoiceDate` to proper datetime format
- Removed rows with missing `CustomerID`
- Removed cancelled orders (InvoiceNo starting with 'C')
- Filtered out rows with zero/negative `Quantity` or `UnitPrice`
- Created a new `TotalPrice` column (`Quantity × UnitPrice`)

**Result:** Dataset cleaned from ~542,000 rows down to ~398,000 usable rows.

## 🔍 Exploratory Data Analysis
- Sales by country
- Top-selling products by quantity
- Monthly sales trend
- Top customers by spend
- Correlation between Quantity, UnitPrice, and TotalPrice

##  Visualizations
1. **Top 10 Countries by Sales** — Bar chart
2. **Top 10 Best-Selling Products** — Horizontal bar chart
3. **Monthly Sales Trend** — Line chart
4. **Correlation Heatmap** — Quantity, UnitPrice, TotalPrice

## 💡 Key Insights
-  The United Kingdom generates ~25x more sales than the next highest country (Netherlands), consistent with the retailer being UK-based.
- 🎁 "PAPER CRAFT, LITTLE BIRDIE" is the best-selling product with over 168,000 units sold.
- 📅 Sales rise sharply from September through November — likely due to wholesale customers restocking before the holiday season.
- 💰 Quantity and TotalPrice are strongly correlated (0.91), while UnitPrice barely correlates with TotalPrice (0.08) — showing revenue is driven mainly by order volume, not by expensive individual items.

## 🚀 How to Run
1. Clone this repository
2. Install dependencies: `pip install pandas matplotlib seaborn`
3. Place `online_retail.csv` in the same folder as `analysis.py`
4. Run: `python analysis.py`

##  Author
**Pavankalyan Adepu**
Data Analytics Intern — CodeAlpha
