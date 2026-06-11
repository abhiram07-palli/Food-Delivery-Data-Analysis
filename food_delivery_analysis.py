import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("Food Delivery Data Analysis.xlsx")

df.columns = [
    'Order ID',
    'Customer ID',
    'Restaurant Name',
    'Food Category',
    'Order Value',
    'Delivery Time',
    'Delivery Distance',
    'Order Date',
    'Order Time',
    'Customer Rating',
    'Restaurant Rating',
    'Payment Method',
    'Delivery Status',
    'City'
]

print("="*60)
print("FOOD DELIVERY DATA ANALYSIS PROJECT")
print("="*60)

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

df = df.drop_duplicates()

numeric_columns = [
    'Order Value',
    'Delivery Time',
    'Delivery Distance',
    'Customer Rating',
    'Restaurant Rating'
]

for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

categorical_columns = [
    'Customer ID',
    'Restaurant Name',
    'Food Category',
    'Payment Method',
    'Delivery Status',
    'City'
]

for col in categorical_columns:
    df[col] = df[col].fillna(df[col].mode()[0])

df['Order Date'] = pd.to_datetime(df['Order Date'])

df['Order Time'] = pd.to_datetime(
    df['Order Time'],
    format='%H:%M'
)

df['Hour'] = df['Order Time'].dt.hour

print("\nSummary Statistics:")
print(df.describe())

total_orders = df['Order ID'].count()
total_revenue = df['Order Value'].sum()
avg_delivery_time = df['Delivery Time'].mean()
avg_customer_rating = df['Customer Rating'].mean()

print("\n========== KPI REPORT ==========")
print("Total Orders:", total_orders)
print("Total Revenue: ₹", round(total_revenue, 2))
print("Average Delivery Time:", round(avg_delivery_time, 2))
print("Average Customer Rating:", round(avg_customer_rating, 2))

food_category = df['Food Category'].value_counts()

print("\nFood Category Analysis")
print(food_category)

plt.figure(figsize=(8,5))
food_category.plot(kind='bar')
plt.title('Most Popular Food Categories')
plt.xlabel('Food Category')
plt.ylabel('Orders')
plt.tight_layout()
plt.show()

restaurant_orders = df['Restaurant Name'].value_counts()

print("\nRestaurant Analysis")
print(restaurant_orders)

plt.figure(figsize=(8,5))
restaurant_orders.plot(kind='bar')
plt.title('Top Restaurants')
plt.xlabel('Restaurant')
plt.ylabel('Orders')
plt.tight_layout()
plt.show()

restaurant_revenue = df.groupby('Restaurant Name')['Order Value'].sum()

print("\nRestaurant Revenue")
print(restaurant_revenue)

plt.figure(figsize=(8,5))
restaurant_revenue.sort_values().plot(kind='barh')
plt.title('Restaurant-wise Revenue')
plt.xlabel('Revenue')
plt.tight_layout()
plt.show()

category_revenue = df.groupby('Food Category')['Order Value'].sum()

print("\nCategory Revenue")
print(category_revenue)

plt.figure(figsize=(7,7))
category_revenue.plot(kind='pie', autopct='%1.1f%%')
plt.title('Revenue Share by Food Category')
plt.ylabel('')
plt.show()

customer_orders = df['Customer ID'].value_counts()

print("\nTop Customers")
print(customer_orders.head(10))

customer_spending = df.groupby('Customer ID')['Order Value'].sum()

print("\nTop Customer Spending")
print(customer_spending.sort_values(ascending=False).head(10))

delivery_status = df['Delivery Status'].value_counts()

print("\nDelivery Status")
print(delivery_status)

plt.figure(figsize=(6,6))
delivery_status.plot(kind='pie', autopct='%1.1f%%')
plt.title('Delivery Status Distribution')
plt.ylabel('')
plt.show()

city_orders = df.groupby('City')['Order ID'].count()

print("\nCity-wise Orders")
print(city_orders)

plt.figure(figsize=(8,5))
city_orders.plot(kind='bar')
plt.title('City-wise Orders')
plt.xlabel('City')
plt.ylabel('Orders')
plt.tight_layout()
plt.show()

city_revenue = df.groupby('City')['Order Value'].sum()

print("\nCity-wise Revenue")
print(city_revenue)

plt.figure(figsize=(8,5))
city_revenue.plot(kind='bar')
plt.title('City-wise Revenue')
plt.xlabel('City')
plt.ylabel('Revenue')
plt.tight_layout()
plt.show()

hourly_orders = df['Hour'].value_counts().sort_index()

print("\nPeak Ordering Hours")
print(hourly_orders)

plt.figure(figsize=(10,5))
hourly_orders.plot(kind='line', marker='o')
plt.title('Peak Ordering Hours')
plt.xlabel('Hour')
plt.ylabel('Orders')
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
plt.scatter(df['Delivery Distance'], df['Delivery Time'])
plt.title('Delivery Distance vs Delivery Time')
plt.xlabel('Delivery Distance (KM)')
plt.ylabel('Delivery Time (Minutes)')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
plt.hist(df['Order Value'], bins=10)
plt.title('Order Value Distribution')
plt.xlabel('Order Value')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

numeric_df = df.select_dtypes(include=np.number)

plt.figure(figsize=(10,6))
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.show()

df.to_excel("Cleaned_Food_Delivery_Data.xlsx", index=False)

print("\nCleaned Dataset Saved Successfully")

print("\n========== BUSINESS INSIGHTS ==========")
print("Most Popular Food Category:", df['Food Category'].value_counts().idxmax())
print("Top Restaurant:", df['Restaurant Name'].value_counts().idxmax())
print("Highest Revenue City:", city_revenue.idxmax())
print("Average Delivery Time:", round(avg_delivery_time, 2), "Minutes")
print("Customer Satisfaction Score:", round(avg_customer_rating, 2), "/5")
print("\nProject Completed Successfully")