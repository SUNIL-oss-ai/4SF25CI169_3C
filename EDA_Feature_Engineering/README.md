# Exploratory Data Analysis (EDA) and Feature Engineering

## Student Details

- **Name:** SUNIL G NAIK
- **USN:** 4SF25CI169
- **Section:** 3C
- **Branch:** Artificial Intelligence and Machine Learning (AIML)

---

## 1. Project Overview

This project focuses on Exploratory Data Analysis (EDA), data cleaning, data visualization, and feature engineering using the Online Retail II dataset.

The main objective is to understand retail transaction patterns, identify data quality issues, discover meaningful insights, and create useful features for further data analysis and machine learning applications.

## 2. Dataset Description

**Dataset Name:** Online Retail II

**Dataset Source:** [Online Retail II Dataset – Hugging Face](https://huggingface.co/datasets/attik/Online-Retail-II-UCI/blob/main/online_retail_II.csv)

The dataset contains online retail transactions with information about invoices, products, quantities, prices, customers, transaction dates, and countries.

### Original Dataset Information

| Description | Value |
|---|---:|
| Total Rows | 1,067,371 |
| Total Columns | 8 |
| Unique Invoices | 53,628 |
| Unique Products | 5,305 |
| Unique Countries | 43 |
| Deep Memory Usage | Approximately 345.12 MB |

### Important Attributes

| Attribute | Description |
|---|---|
| Invoice | Invoice number |
| StockCode | Product identification code |
| Description | Product description |
| Quantity | Number of products purchased or returned |
| InvoiceDate | Date and time of transaction |
| Price | Unit price of the product |
| Customer ID | Customer identification number |
| Country | Customer's country |

## 3. Data Cleaning and Preprocessing

The original dataset was examined to identify missing values, duplicate records, invalid values, inconsistent data types, and potential outliers.

### Data Quality Issues Identified

- Missing Description values: 4,382.
- Missing Customer ID values: 243,007.
- Duplicate records: 34,335.
- Negative quantity records: 22,950.
- Negative price records: 5.
- Zero price records: 6,202.

### Data Cleaning Operations

1. **Duplicate Removal:** Removed 34,335 exact duplicate records.
2. **Missing Descriptions:** Replaced missing descriptions with "Unknown".
3. **Missing Customer IDs:** Retained missing Customer IDs because the actual customer information could not reliably be recovered.
4. **Negative Prices:** Removed 5 records containing negative prices.
5. **Negative Quantities:** Retained negative quantities because they may represent product returns or cancellations.
6. **Date Conversion:** Converted InvoiceDate from string format to datetime format.
7. **Cancellation Identification:** Created an Is_Cancelled feature using invoice numbers beginning with the letter "C".

### Data Cleaning Results

| Description | Result |
|---|---:|
| Original Dataset | 1,067,371 × 8 |
| Cleaned Dataset | 1,033,031 × 9 |
| Duplicate Records After Cleaning | 0 |
| Cancelled Invoice Records | 19,104 |
| Non-cancelled Invoice Records | 1,013,927 |

Missing Customer IDs remain in the cleaned dataset.

### Outlier Detection

The Interquartile Range (IQR) method was used to identify potential outliers in Quantity and Price.

| Column | Lower Limit | Upper Limit | Potential Outliers |
|---|---:|---:|---:|
| Quantity | -12.5 | 23.5 | 114,434 |
| Price | -3.1 | 8.5 | 66,191 |

Potential outliers were retained because unusually large quantities and prices may represent genuine transactions. Negative quantities may also represent product returns.

## 4. Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the characteristics and patterns of the retail dataset.

### Basic Statistical Analysis

The following information was analyzed:

- Dataset dimensions and data types.
- Missing values and duplicate records.
- Unique products and countries.
- Quantity distribution.
- Price distribution.
- Total sales and average product price.
- Unique customers.

### Important EDA Results

| Analysis | Result |
|---|---:|
| Total Net Sales | 19,014,209.838 |
| Average Product Price | 4.77 |
| Total Net Quantity | 10,409,774 |
| Unique Products | 5,305 |
| Unique Customers | 5,942 |

### Top 10 Products by Net Quantity

1. WORLD WAR 2 GLIDERS ASSTD DESIGNS
2. WHITE HANGING HEART T-LIGHT HOLDER
3. ASSORTED COLOUR BIRD ORNAMENT
4. JUMBO BAG RED RETROSPOT
5. BROCADE RING PURSE
6. PACK OF 60 PINK PAISLEY CAKE CASES
7. 60 TEATIME FAIRY CAKE CASES
8. SMALL POPCORN HOLDER
9. PACK OF 72 RETROSPOT CAKE CASES
10. PACK OF 72 RETRO SPOT CAKE CASES

### Top 10 Countries by Net Sales

1. United Kingdom
2. EIRE
3. Netherlands
4. Germany
5. France
6. Australia
7. Switzerland
8. Spain
9. Sweden
10. Denmark

### Additional EDA Analysis

The following additional analyses were performed:

- Monthly sales analysis.
- Average product price by country.
- Correlation analysis between Quantity, Price, and TotalSales.
- Sales analysis by day of the week.
- Top country-product combinations.

### Key Findings and Insights

1. The original dataset contains more than one million transaction records.
2. There are 5,305 unique products in the dataset.
3. Transactions cover 43 countries.
4. United Kingdom recorded the highest net sales.
5. EIRE recorded the second-highest net sales.
6. WORLD WAR 2 GLIDERS ASSTD DESIGNS had the highest net quantity among products.
7. WHITE HANGING HEART T-LIGHT HOLDER was another high-quantity product.
8. The average product price in the cleaned dataset was approximately 4.77.
9. Customer ID was missing in approximately 22.77% of the original records.
10. Duplicate records, negative prices, returns, and unusual values made data cleaning important.

**Note:** Net sales include negative quantities. Some sales visualizations use a filtered dataset containing positive quantities, positive prices, and non-cancelled invoices. Monthly sales figures combine the same calendar month across different years.

### Data Visualizations

Five visualizations were generated:

1. Top 10 Selling Products by Quantity.
2. Top 10 Countries by Sales.
3. Product Price Distribution.
4. Monthly Sales Trend.
5. Correlation Heatmap.

All visualization images are stored in the `images` folder.

## 5. Feature Engineering

Feature engineering was performed to create additional useful attributes from the existing dataset.

A total of 10 new features were created.

### Engineered Features

| Feature | Description |
|---|---|
| Year | Extracts the transaction year |
| Month | Extracts the transaction month |
| Day | Extracts the day of the month |
| Hour | Extracts the transaction hour |
| DayOfWeek | Identifies the day of the week |
| IsWeekend | Identifies whether the transaction occurred on a weekend |
| PriceCategory | Groups products into Low, Medium, and High price categories |
| QuantityCategory | Groups transactions based on quantity |
| InvoiceYearMonth | Combines invoice year and month |
| UnitPriceLog | Applies logarithmic transformation to the product price |

### Feature Validation

After creating the features, validation was performed.

- All 10 engineered features were created successfully.
- No missing values were found in the engineered features.
- Data types were checked.
- Price categories were verified.
- Quantity categories were verified.
- Weekend values were checked.
- The year range was verified as 2009 to 2011.

The validation confirmed that all engineered features were created successfully.

## 6. Technologies and Libraries Used

The following technologies and Python libraries were used:

- **Python:** Programming language.
- **Pandas:** Data loading, cleaning, and manipulation.
- **NumPy:** Numerical operations and feature creation.
- **Matplotlib:** Data visualization.
- **Seaborn:** Statistical visualization and correlation heatmap.
- **Visual Studio Code:** Python development environment.
- **Git and GitHub:** Version control and project hosting.

## 7. Project Folder Structure

The project is organized as follows:

```text
4SF25CI169_3C/
│
├── online_retail_II.csv
│
├── EDA_Feature_Engineering.py
│
├── processed_online_retail.csv
│
├── README.md
│
└── images/
    ├── Top_Products.png
    ├── Top_Countries.png
    ├── Price_Distribution.png
    ├── Monthly_Sales.png
    └── correlation_heatmap.png
```

### Project Files Description

| File or Folder | Description |
|---|---|
| online_retail_II.csv | Original dataset |
| EDA_Feature_Engineering.py | Python source code |
| processed_online_retail.csv | Cleaned dataset with engineered features |
| images/ | Folder containing five EDA visualization images |
| README.md | Project documentation |

## 8. How to Run the Project

### Step 1: Install Python

Install Python on your system.

### Step 2: Install Required Libraries

Run the following command in the terminal:

```bash
pip install pandas numpy matplotlib seaborn
```

### Step 3: Keep the Files Together

Keep the original CSV file and Python script in the main project folder.

### Step 4: Run the Python Program

Open the terminal in the project folder and execute:

```bash
python EDA_Feature_Engineering.py
```

### Step 5: View the Results

The program performs data loading, cleaning, EDA, visualization, feature engineering, validation, and outlier detection.

The processed dataset is saved as:

`processed_online_retail.csv`

## 9. Conclusion

This project demonstrates the practical application of Exploratory Data Analysis and Feature Engineering on a real-world online retail dataset.

The dataset was examined to identify data quality issues, cleaned using suitable preprocessing techniques, and analyzed through statistical methods and visualizations.

Ten meaningful features were engineered and validated successfully. The analysis provided useful insights into product demand, country-wise sales, transaction patterns, and product pricing.

The final processed dataset can be used for further retail analysis and machine learning applications.

---

**Project completed by:** SUNIL G NAIK  
**USN:** 4SF25CI169  
**Section:** 3C  
**Branch:** Artificial Intelligence and Machine Learning