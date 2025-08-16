import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def plot_sales_by_weekday_month(sales_df, theme):
    sales_df['weekday'] = sales_df['datetime'].dt.day_name()
    weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    weekday_sales = sales_df.groupby('weekday')['quantity_sold'].sum().reindex(weekday_order).reset_index()
    sales_df['month'] = sales_df['datetime'].dt.month_name()
    month_order = ['January', 'February', 'March', 'April', 'May', 'June','July', 'August', 'September', 'October', 'November', 'December']
    month_sales = sales_df.groupby('month')['quantity_sold'].sum().reindex(month_order).reset_index()
    plt.figure(figsize=(8, 5))
    sns.barplot(x='weekday', y='quantity_sold', data=weekday_sales, color=theme[2])
    plt.title('Total Sales by Weekday')
    plt.xlabel('Weekday')
    plt.ylabel('Quantity Sold')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    plt.figure(figsize=(10, 5))
    sns.barplot(x='month', y='quantity_sold', data=month_sales, color=theme[2])
    plt.title('Total Sales by Month')
    plt.xlabel('Month')
    plt.ylabel('Quantity Sold')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    pivot_sales = sales_df.pivot_table(
        index='weekday',
        columns='month',
        values='quantity_sold',
        aggfunc='sum'
    ).reindex(index=weekday_order, columns=month_order)
    plt.figure(figsize=(12, 6))
    sns.heatmap(pivot_sales, annot=True, fmt='.0f', linewidths=0.5)
    plt.title('Sales by Weekday and Month')
    plt.tight_layout()
    plt.show()
