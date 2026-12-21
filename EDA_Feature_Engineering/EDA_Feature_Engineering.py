
# ==========================================================
# EXPLORATORY DATA ANALYSIS AND FEATURE ENGINEERING
# Dataset: Online Retail II
# ==========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================================
# TASK 1: DATASET SELECTION AND UNDERSTANDING
# ==========================================================

# Load dataset
df = pd.read_csv("online_retail_II.csv")

print("\nDATASET LOADED SUCCESSFULLY!")

# First five records
print("\nFIRST FIVE RECORDS:")
print(df.head())

# Dataset dimensions
print("\nDATASET SHAPE:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Data types
print("\nDATA TYPES:")
print(df.dtypes)

# Dataset information
print("\nDATASET INFORMATION:")
df.info()

# Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe(include="all"))

# Memory usage
print("\nMEMORY USAGE:")
print(df.memory_usage(deep=True).sum() / (1024 * 1024), "MB")


# ==========================================================
# TASK 2: DATA QUALITY ASSESSMENT
# ==========================================================

# 1. Check missing values

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nMISSING VALUE PERCENTAGE:")
print((df.isnull().sum() / len(df)) * 100)


# 2. Check duplicate records

print("\nDUPLICATE RECORDS:")
print("Total duplicates:", df.duplicated().sum())


# 3. Check data types

print("\nCURRENT DATA TYPES:")
print(df.dtypes)


# 4. Check unique values in categorical columns

print("\nUNIQUE COUNTRIES:")
print(df["Country"].nunique())

print("\nUNIQUE PRODUCTS:")
print(df["StockCode"].nunique())


# 5. Check invalid quantity values

print("\nQUANTITY ANALYSIS:")
print(df["Quantity"].describe())

print("Negative quantities:", (df["Quantity"] < 0).sum())
print("Zero quantities:", (df["Quantity"] == 0).sum())


# 6. Check invalid price values

print("\nPRICE ANALYSIS:")
print(df["Price"].describe())

print("Negative prices:", (df["Price"] < 0).sum())
print("Zero prices:", (df["Price"] == 0).sum())


# 7. Check missing customer IDs

print("\nMISSING CUSTOMER IDs:")
print(df["Customer ID"].isnull().sum())


# 8. Check missing descriptions

print("\nMISSING DESCRIPTIONS:")
print(df["Description"].isnull().sum())


print("\nTASK 2: INITIAL DATA QUALITY ASSESSMENT COMPLETED!")



# ==========================================================
# INVESTIGATION OF DATA QUALITY ISSUES
# ==========================================================

# 1. Display records with negative quantities

print("\nRECORDS WITH NEGATIVE QUANTITY:")
print(df[df["Quantity"] < 0].head(10))


# 2. Display records with negative prices

print("\nRECORDS WITH NEGATIVE PRICE:")
print(df[df["Price"] < 0])


# 3. Display records with zero prices

print("\nRECORDS WITH ZERO PRICE:")
print(df[df["Price"] == 0].head(10))


# 4. Display records with missing customer IDs

print("\nRECORDS WITH MISSING CUSTOMER ID:")
print(df[df["Customer ID"].isnull()].head(10))


# 5. Display records with missing descriptions

print("\nRECORDS WITH MISSING DESCRIPTION:")
print(df[df["Description"].isnull()].head(10))


# 6. Display duplicate records

print("\nDUPLICATE RECORD EXAMPLES:")
print(df[df.duplicated(keep=False)].head(10))


print("\nINVESTIGATION COMPLETED!")


# ==========================================================
# TASK 2: DATA CLEANING
# ==========================================================

# Create a copy of original dataset
cleaned_df = df.copy()

# 1. Remove exact duplicate records
cleaned_df = cleaned_df.drop_duplicates()

# 2. Convert InvoiceDate into datetime format
cleaned_df["InvoiceDate"] = pd.to_datetime(
    cleaned_df["InvoiceDate"], errors="coerce"
)

# 3. Fill missing product descriptions
cleaned_df["Description"] = cleaned_df["Description"].fillna("Unknown")

# 4. Remove records with negative prices
cleaned_df = cleaned_df[cleaned_df["Price"] >= 0]

# 5. Create cancellation indicator
cleaned_df["Is_Cancelled"] = cleaned_df["Invoice"].str.startswith("C")

# 6. Display cleaning results
print("\n========== DATA CLEANING RESULTS ==========")

print("\nOriginal dataset shape:", df.shape)

print("Cleaned dataset shape:", cleaned_df.shape)

print("\nMissing values after cleaning:")
print(cleaned_df.isnull().sum())

print("\nDuplicate records after cleaning:")
print(cleaned_df.duplicated().sum())

print("\nCancelled transactions:")
print(cleaned_df["Is_Cancelled"].value_counts())

print("\nDATA CLEANING COMPLETED!")

# ==========================================================
# TASK 3: EXPLORATORY DATA ANALYSIS
# ==========================================================

# 1. Calculate total sales
cleaned_df["TotalSales"] = (
    cleaned_df["Quantity"] * cleaned_df["Price"]
)

# 2. Display basic statistics
print("\n========== EDA ANALYSIS ==========")

print("\nTotal Sales:")
print(cleaned_df["TotalSales"].sum())

print("\nAverage Product Price:")
print(cleaned_df["Price"].mean())

print("\nTotal Quantity Sold:")
print(cleaned_df["Quantity"].sum())

print("\nNumber of Unique Products:")
print(cleaned_df["StockCode"].nunique())

print("\nNumber of Unique Customers:")
print(cleaned_df["Customer ID"].nunique())

print("\nTop 10 Selling Products:")
print(
    cleaned_df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Countries by Sales:")
print(
    cleaned_df.groupby("Country")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== BASIC EDA COMPLETED ==========")


# ==========================================================
# TASK 3: EDA VISUALIZATIONS
# ==========================================================

# Create dataset for normal sales analysis
sales_df = cleaned_df[
    (cleaned_df["Quantity"] > 0) &
    (cleaned_df["Price"] > 0) &
    (~cleaned_df["Is_Cancelled"])
].copy()

sales_df["TotalSales"] = sales_df["Quantity"] * sales_df["Price"]

# 1. Top 10 selling products
top_products = (
    sales_df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Selling Products")
plt.xlabel("Quantity Sold")
plt.ylabel("Product")
plt.tight_layout()
plt.show()


# 2. Sales by country
country_sales = (
    sales_df.groupby("Country")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
country_sales.sort_values().plot(kind="barh")
plt.title("Top 10 Countries by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Country")
plt.tight_layout()
plt.show()


# 3. Product price distribution
plt.figure(figsize=(10, 6))
sns.histplot(
    sales_df[sales_df["Price"] <= 50]["Price"],
    bins=30,
    kde=True
)
plt.title("Distribution of Product Prices (up to 50)")
plt.xlabel("Product Price")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


# 4. Monthly sales trend
sales_df["Month"] = sales_df["InvoiceDate"].dt.to_period("M")

monthly_sales = (
    sales_df.groupby("Month")["TotalSales"]
    .sum()
)

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

print("\nALL FOUR EDA GRAPHS GENERATED SUCCESSFULLY!")




# ==========================================
# TASK 4: FEATURE ENGINEERING
# ==========================================

print("\n========== FEATURE ENGINEERING ==========")

# 1. Extract Year
cleaned_df["Year"] = cleaned_df["InvoiceDate"].dt.year

# 2. Extract Month
cleaned_df["Month"] = cleaned_df["InvoiceDate"].dt.month

# 3. Extract Day
cleaned_df["Day"] = cleaned_df["InvoiceDate"].dt.day

# 4. Extract Hour
cleaned_df["Hour"] = cleaned_df["InvoiceDate"].dt.hour

# 5. Extract Day of Week
cleaned_df["DayOfWeek"] = cleaned_df["InvoiceDate"].dt.day_name()

# 6. Identify Weekend
cleaned_df["IsWeekend"] = (
    cleaned_df["InvoiceDate"].dt.dayofweek >= 5
)

# 7. Categorize Product Price
cleaned_df["PriceCategory"] = pd.cut(
    cleaned_df["Price"],
    bins=[-0.01, 5, 20, np.inf],
    labels=["Low", "Medium", "High"]
)

# 8. Categorize Quantity
conditions = [
    cleaned_df["Quantity"] < 0,
    cleaned_df["Quantity"] == 0,
    cleaned_df["Quantity"].between(1, 10),
    cleaned_df["Quantity"].between(11, 50),
    cleaned_df["Quantity"] > 50
]

choices = [
    "Return/Negative",
    "Zero",
    "Low",
    "Medium",
    "High"
]

cleaned_df["QuantityCategory"] = np.select(
    conditions, choices, default="Other"
)

# 9. Create Invoice Year-Month
cleaned_df["InvoiceYearMonth"] = (
    cleaned_df["InvoiceDate"].dt.to_period("M").astype(str)
)

# 10. Calculate Log of Unit Price
cleaned_df["UnitPriceLog"] = np.log1p(cleaned_df["Price"])

# Display new features
print("\nNewly Created Features:")

new_features = [
    "Year",
    "Month",
    "Day",
    "Hour",
    "DayOfWeek",
    "IsWeekend",
    "PriceCategory",
    "QuantityCategory",
    "InvoiceYearMonth",
    "UnitPriceLog"
]

print(cleaned_df[new_features].head())

print("\nTotal New Features Created:", len(new_features))

# Save processed dataset
cleaned_df.to_csv("processed_online_retail.csv", index=False)

print("\nProcessed dataset saved successfully!")





# ==========================================
# ADDITIONAL EDA: BIVARIATE AND MULTIVARIATE
# ==========================================

print("\n========== ADDITIONAL EDA ANALYSIS ==========")

# 1. Sales by month
monthly_sales = sales_df.groupby(
    sales_df["InvoiceDate"].dt.month
)["TotalSales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# 2. Average price by country
country_price = sales_df.groupby("Country")["Price"].mean().sort_values(
    ascending=False
)

print("\nAverage Product Price by Country (Top 10):")
print(country_price.head(10))

# 3. Quantity and price relationship
print("\nCorrelation between Quantity and Price:")
print(sales_df[["Quantity", "Price", "TotalSales"]].corr())

# 4. Sales by weekday
weekday_sales = sales_df.groupby(
    sales_df["InvoiceDate"].dt.day_name()
)["TotalSales"].sum()

print("\nSales by Day of Week:")
print(weekday_sales)

# 5. Multivariate analysis: country and product sales
country_product = sales_df.groupby(
    ["Country", "Description"]
)["TotalSales"].sum().sort_values(ascending=False)

print("\nTop 10 Country-Product Combinations:")
print(country_product.head(10))

# 6. Correlation heatmap
plt.figure(figsize=(8, 5))

sns.heatmap(
    sales_df[["Quantity", "Price", "TotalSales"]].corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()

print("\nADDITIONAL EDA COMPLETED!")





# ==========================================
# TASK 4: FEATURE VALIDATION
# ==========================================

print("\n========== FEATURE VALIDATION ==========")

# List of 10 engineered features
new_features = [
    "Year",
    "Month",
    "Day",
    "Hour",
    "DayOfWeek",
    "IsWeekend",
    "PriceCategory",
    "QuantityCategory",
    "InvoiceYearMonth",
    "UnitPriceLog"
]

# Display data types
print("\nDATA TYPES OF ENGINEERED FEATURES:")
print(cleaned_df[new_features].dtypes)

# Check missing values
print("\nMISSING VALUES IN ENGINEERED FEATURES:")
print(cleaned_df[new_features].isnull().sum())

# Display sample records
print("\nSAMPLE OF ENGINEERED FEATURES:")
print(cleaned_df[new_features].head())

# Check date ranges
print("\nYEAR RANGE:")
print(cleaned_df["Year"].min(), "to", cleaned_df["Year"].max())

# Check price categories
print("\nPRICE CATEGORIES:")
print(cleaned_df["PriceCategory"].value_counts())

# Check quantity categories
print("\nQUANTITY CATEGORIES:")
print(cleaned_df["QuantityCategory"].value_counts())

# Check weekend values
print("\nWEEKEND VALUES:")
print(cleaned_df["IsWeekend"].value_counts())

print("\nFEATURE VALIDATION COMPLETED SUCCESSFULLY!")



# ==========================================
# OUTLIER DETECTION USING IQR METHOD
# ==========================================

print("\n========== OUTLIER DETECTION ==========")

columns = ["Quantity", "Price"]

for col in columns:

    Q1 = cleaned_df[col].quantile(0.25)
    Q3 = cleaned_df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = cleaned_df[
        (cleaned_df[col] < lower_limit) |
        (cleaned_df[col] > upper_limit)
    ]

    print("\nColumn:", col)
    print("Lower Limit:", lower_limit)
    print("Upper Limit:", upper_limit)
    print("Number of Potential Outliers:", len(outliers))

print("\nOUTLIER DETECTION COMPLETED!")
