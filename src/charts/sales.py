import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_best_selling_products(sales_df):
    best_selling_products = sales_df.groupby(by=['item_name', 'item_code'])['quantity_sold'].sum().reset_index(name='quantity_sold').sort_values(by='quantity_sold', ascending=False).head(10)
    plt.figure(figsize=(6, 6))
    plt.bar('item_name', 'quantity_sold', data=best_selling_products, color='#FFB6B9')
    plt.plot('item_name', 'quantity_sold', data=best_selling_products, marker='d', color='#141E46')
    plt.title('Best-selling products')
    plt.xlabel('Product')
    plt.ylabel('Quantity sold')
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()

def plot_sales_breakdown_by_category(sales_df):
    category_sales = sales_df.groupby('category_name')['quantity_sold'].sum().reset_index()
    plt.figure(figsize=(8, 8))
    plt.pie(
        category_sales['quantity_sold'],
        labels=category_sales['category_name'],
        autopct='%1.1f%%',
        startangle=140,
        wedgeprops={'edgecolor': 'white'}
    )
    plt.title('Sales Breakdown by Category')
    plt.tight_layout()
    plt.show()

def plot_sales_with_discounts(sales_df):
    sales_with_or_without_discounts = (sales_df['discount'].value_counts(normalize=True) * 100).reset_index(name='sales')
    plt.figure(figsize=(6, 6))
    bars = plt.bar('discount', 'sales', data=sales_with_or_without_discounts, color='#FFB6B9')
    plt.gca().bar_label(bars, fmt='%.1f', label_type='edge', padding=3)
    plt.title('Sales with/without discounts')
    plt.xlabel('Discount')
    plt.ylabel('Sales')
    plt.tight_layout()
    plt.show()

def plot_monthly_sales_evolution(sales_df):
    monthly_sales = sales_df[sales_df['sale_or_return'] == 'sale'].groupby(sales_df['datetime'].dt.month)['quantity_sold'].sum().reset_index(name='quantity_sold')
    plt.figure(figsize=(6, 6))
    plt.plot('datetime', 'quantity_sold', data=monthly_sales, marker='o', color='#141E46')
    plt.title('Evolution of monthly sales')
    plt.xlabel('Month')
    plt.ylabel('Quantity sold')
    plt.tight_layout()
    plt.show()