#Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#Load the dataset
df = pd.read_csv("online_retail.csv", encoding="Latin1")

#view the first 5 rows to understand data structure
print(df.head())

#Check number of rows and columns
print(df.shape)

#Check coloumn data types and non-null values
print(df.info())

#Check for missing values in each column
print(df.isnull().sum())

#-------DATA CLEANING-------

#Convert InvoiceDate column from text to datetime format, drop rows with missing CustomerID, remove canceled transactions, and filter out rows with non-positive Quantity or UnitPrice. Then, calculate TotalPrice for each transaction.
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

#Remove rows with missing CustomerID(can't analyze without unknown customers)
df = df.dropna(subset=["CustomerID"])

#Remove cancelled orders (InvoiceNo starting with 'C')
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

#Remove invalid rows with zero or negative Quantity or Price
df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
#Create a new column for total price per order line
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']


#-------EDA: Asking Questions-------
# Which country generates the most sales?
country_sales = df.groupby('Country')['TotalPrice'].sum().sort_values(ascending=False)
print(country_sales.head(10))

# Which products sell the most (by quantity)?
top_products = df.groupby('Description')['TotalPrice'].sum().sort_values(ascending=False)
print(top_products.head(10))

# How do sales trend month by month?
monthly_sales = df.groupby(df['InvoiceDate'].dt.to_period('M'))['TotalPrice'].sum()
print(monthly_sales)

# Who are the top - spending customers?                        
top_customers = df.groupby('CustomerID')['TotalPrice'].sum().sort_values(ascending=False)
print(top_customers.head(10))

# Check correlation between Quantity, UnitPrice, and TotalPrice                    
print(df[['Quantity', 'UnitPrice', 'TotalPrice']].corr())

#-------DATA VISUALIZATION--------

#Chart 1: Top 10 Countries by Sales
plt.figure(figsize=(10, 6))
country_sales.head(10).plot(kind='bar')
plt.title('Top 10 Countries by Total Sales')
plt.xlabel('Country')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.show()
#Chart 2: Top 10 Best-Selling Products
plt.figure(figsize=(10, 6))
top_products.head(10).plot(kind='barh', color='green')
plt.title('Top 10 Best-Selling Products')
plt.xlabel('Quantity Sold')
plt.ylabel('Product')
plt.tight_layout()
plt.show()
#Chart 3: Monthly Sales Trend
plt.figure(figsize=(12, 6))
monthly_sales.plot(kind='line', marker='o', color='teal')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
#Chart 4: Correlation Heatmap
plt.figure(figsize=(6, 5))
sns.heatmap(df[['Quantity', 'UnitPrice', 'TotalPrice']].corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')                  
plt.tight_layout()
plt.show()



#Project: Online Retail Data Analysis
#CodeAlpha Data Analytics Internship
#Task 2 : Exploratory Data Analysis (EDA)
#Task 3 : Data Visualization

#Dataset: Online Retail Dataset
#UK-based online retail store data from Dec 2010 to Dec2011

#Key Insights:
# - The United Kingdom generates the vast majority of sales
# "PAPER CRAFT , LITTLE BIRDIE" is the best-selling product
# - Sales peak sharply in sep - nov, likely due to wholesale
# restocking before the holiday season
# - Quantity and TotalPrice are strongly correlated (0.91),

#Project by: Pavankalyan Adepu