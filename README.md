# Food Delivery Data Analysis Using Power BI

## Project Overview

This project analyzes food delivery data using Python and Power BI to generate business insights related to revenue, customer behavior, restaurant performance, and delivery efficiency.

The objective is to transform raw data into interactive dashboards that help stakeholders make data-driven decisions.

## Dataset Information

The dataset contains 100 records and 14 columns:

* Order ID
* Customer ID
* Restaurant Name
* Food Category
* Order Value (₹)
* Delivery Time (Minutes)
* Delivery Distance (KM)
* Order Date
* Order Time
* Customer Rating
* Restaurant Rating
* Payment Method
* Delivery Status
* City

The dataset also contains missing values and duplicate records for data cleaning and preprocessing practice.

## Tools & Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Power BI
* VS Code
* GitHub

## Project Workflow

### 1. Data Collection

Imported the Food Delivery dataset from Excel.

### 2. Data Cleaning

* Identified missing values
* Checked duplicate records
* Verified column names and data types
* Created derived columns for analysis

### 3. Exploratory Data Analysis

* Dataset shape and structure
* Summary statistics
* Revenue analysis
* Customer behavior analysis
* Restaurant performance analysis

### 4. Dashboard Development

Created interactive dashboards in Power BI.

## Dashboard Pages

### Page 1: Executive Overview

* Total Orders
* Total Revenue
* Average Delivery Time
* Average Customer Rating
* Revenue by City
* Orders by Food Category
* Delivery Status Analysis

### Page 2: Revenue Analysis

* Revenue by Restaurant
* Revenue by Food Category
* Revenue by City
* Top Revenue Restaurants

### Page 3: Customer Analysis

* Total Customers
* Customer Rating Analysis
* Top Customers by Spending
* Payment Method Analysis
* Customers by City

### Page 4: Restaurant Performance

* Total Restaurants
* Average Restaurant Rating
* Top Restaurants by Orders
* Top Restaurants by Revenue
* Revenue vs Restaurant Rating

### Page 5: Delivery Analysis

* Average Delivery Time
* Average Delivery Distance
* Delivery Status Analysis
* Peak Ordering Hours
* Distance vs Delivery Time

## Key Insights

* Certain cities generated higher revenue than others.
* Restaurants with higher ratings generally earned higher revenue.
* UPI emerged as a popular payment method.
* Customer ratings remained consistently positive.
* Delivery distance influenced delivery time.
* Peak ordering hours were observed during lunch and evening periods.

## Challenges Faced

* Handling missing values and duplicate records.
* Resolving column name mismatches during Python analysis.
* Creating calculated columns for time-based analysis.
* Configuring Power BI visualizations and slicers.
* Designing interactive dashboards with meaningful insights.

## Future Enhancements

* Real-time dashboard integration.
* Predictive analytics using Machine Learning.
* Customer segmentation.
* Demand forecasting.
* Delivery route optimization.

## Repository Structure

Food-Delivery-Data-Analysis/

├── Dataset/

│ └── Food Delivery Data Analysis.xlsx

├── Python/

│ └── food_delivery_analysis.py

├── PowerBI/

│ └── Food_Delivery_Dashboard.pbix

├── Screenshots/

│ ├── Dashboard_Page1.png

│ ├── Dashboard_Page2.png

│ ├── Dashboard_Page3.png

│ ├── Dashboard_Page4.png

│ └── Dashboard_Page5.png

├── Report/

│ └── Food_Delivery_Project_Report.pdf

└── README.md

## Conclusion

This project demonstrates how Python and Power BI can be used together to transform raw food delivery data into actionable business insights. The dashboards provide a comprehensive view of revenue, customer behavior, restaurant performance, and delivery operations.

## Author

Abhiram
