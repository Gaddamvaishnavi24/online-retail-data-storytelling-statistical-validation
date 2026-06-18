import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind

print("="*60)
print("ONLINE RETAIL DATA STORYTELLING PROJECT")
print("="*60)

df = pd.read_excel("Online Retail.xlsx")

print("\nDataset Loaded Successfully")
print("Shape:", df.shape)


df.dropna(subset=['CustomerID'], inplace=True)

df = df[df['Quantity'] > 0]
df = df[df['UnitPrice'] > 0]

df['CustomerID'] = df['CustomerID'].astype(int)

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

df['Revenue'] = df['Quantity'] * df['UnitPrice']

print("\nAfter Cleaning")
print("Shape:", df.shape)

total_revenue = round(df['Revenue'].sum(),2)
total_orders = df['InvoiceNo'].nunique()
total_customers = df['CustomerID'].nunique()

avg_order_value = round(
    total_revenue / total_orders,2
)

customer_orders = (
    df.groupby('CustomerID')['InvoiceNo']
    .nunique()
)

repeat_customers = (
    customer_orders[customer_orders > 1]
    .count()
)

repeat_purchase_rate = round(
    (repeat_customers/total_customers)*100,2
)

print("\n")
print("="*60)
print("KPI SUMMARY")
print("="*60)

print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Average Order Value:", avg_order_value)
print("Repeat Purchase Rate:", repeat_purchase_rate,"%")

print("\n")
print("="*60)
print("TOP 10 PRODUCTS")
print("="*60)

top_products = (
    df.groupby('Description')['Revenue']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)

print("\n")
print("="*60)
print("TOP 10 COUNTRIES")
print("="*60)

top_countries = (
    df.groupby('Country')['Revenue']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_countries)

df['Month'] = (
    df['InvoiceDate']
    .dt.to_period('M')
    .astype(str)
)

monthly_sales = (
    df.groupby('Month')['Revenue']
    .sum()
)

customer_revenue = (
    df.groupby('CustomerID')['Revenue']
    .sum()
)

top_customers = (
    customer_revenue
    .sort_values(ascending=False)
    .head(10)
)

print("\n")
print("="*60)
print("TOP 10 CUSTOMERS")
print("="*60)

print(top_customers)

print("\n")
print("="*60)
print("HYPOTHESIS TESTING")
print("="*60)

repeat_customer_ids = (
    customer_orders[customer_orders > 1]
    .index
)

one_time_customer_ids = (
    customer_orders[customer_orders == 1]
    .index
)

repeat_revenue = (
    customer_revenue.loc[repeat_customer_ids]
)

one_time_revenue = (
    customer_revenue.loc[one_time_customer_ids]
)

t_stat, p_value = ttest_ind(
    repeat_revenue,
    one_time_revenue,
    equal_var=False
)

print("T-Statistic :", round(t_stat,4))
print("P-Value :", p_value)

alpha = 0.05

if p_value < alpha:
    print("\nResult:")
    print("Reject Null Hypothesis")
    print("Repeat customers generate significantly higher revenue.")
else:
    print("\nResult:")
    print("Fail to Reject Null Hypothesis")
    print("No significant difference found.")

mean_diff = (
    repeat_revenue.mean()
    -
    one_time_revenue.mean()
)

se = np.sqrt(
    repeat_revenue.var()/len(repeat_revenue)
    +
    one_time_revenue.var()/len(one_time_revenue)
)

lower_ci = mean_diff - 1.96 * se
upper_ci = mean_diff + 1.96 * se

print("\n95% Confidence Interval")

print("Lower Bound:", round(lower_ci,2))
print("Upper Bound:", round(upper_ci,2))

print("\n")
print("="*60)
print("DATA STORY")
print("="*60)

print("""
1. Online Retail generated substantial revenue.

2. A small group of customers contributes
   a large percentage of revenue.

3. Repeat customers represent the majority
   of profitable customers.

4. The United Kingdom dominates sales.

5. Certain products drive most revenue.

6. Statistical testing confirms whether
   repeat customers significantly outperform
   one-time customers.

Business Recommendation:
- Launch loyalty programs
- Retain repeat customers
- Promote high-performing products
- Expand in top-performing regions
""")


plt.figure(figsize=(12,6))

monthly_sales.plot()

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.grid(True)

plt.show()


plt.figure(figsize=(10,6))

top_countries.plot(kind='bar')

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Country")
plt.ylabel("Revenue")

plt.tight_layout()

plt.show()

plt.figure(figsize=(12,6))

top_products.plot(kind='bar')

plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.tight_layout()

plt.show()

plt.figure(figsize=(8,6))

plt.boxplot(
    [repeat_revenue, one_time_revenue],
    labels=['Repeat Customers',
            'One-Time Customers']
)

plt.title("Revenue Comparison")
plt.ylabel("Revenue")

plt.show()

print("\n")
print("="*60)
print("FINAL BUSINESS CONCLUSION")
print("="*60)

if p_value < 0.05:
    print("""
The statistical test proves that
repeat customers generate significantly
higher revenue than one-time customers.

The company should focus on:

1. Customer Retention
2. Loyalty Programs
3. Personalized Marketing
4. Re-engagement Campaigns

These strategies can improve
long-term profitability.
""")
else:
    print("""
No significant revenue difference
was found between customer groups.

Further investigation is recommended.
""")

print("\nPROJECT COMPLETED SUCCESSFULLY")