import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_income_distribution(sales_df):
    plt.figure(figsize=(10, 6))
    sns.violinplot(x='category_name', y='unit_selling_price(DH/kg)', data=sales_df, palette='muted')
    plt.title('Income Distribution by Category (Violin Plot)')
    plt.xlabel('Category')
    plt.ylabel('Unit Selling Price (DH/kg)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_cumulative_income(sales_df):
    income_cumulative = (
        sales_df.groupby(['datetime', 'category_name'])['unit_selling_price(DH/kg)']
        .sum()
        .groupby('category_name')
        .cumsum()
        .reset_index()
    )
    
    plt.figure(figsize=(12, 6))
    for cat in sales_df['category_name'].unique():
        cat_data = income_cumulative[income_cumulative['category_name'] == cat]
        plt.fill_between(cat_data['datetime'], cat_data['unit_selling_price(DH/kg)'], label=cat, alpha=0.5)

    plt.title('Cumulative Income by Category Over Time')
    plt.xlabel('Date')
    plt.ylabel('Cumulative Income (DH/kg)')
    plt.legend(title='Category')
    plt.tight_layout()
    plt.show()