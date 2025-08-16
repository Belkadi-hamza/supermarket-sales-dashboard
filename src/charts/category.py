import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def sales_breakdown_by_category(sales_df):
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

def income_distribution_by_category(sales_df):
    income_by_category = sales_df.groupby('category_name')['unit_selling_price(DH/kg)'].sum().reset_index()
    plt.figure(figsize=(8, 8))
    plt.pie(
        income_by_category['unit_selling_price(DH/kg)'],
        labels=income_by_category['category_name'],
        autopct='%1.1f%%',
        startangle=140,
        wedgeprops={'edgecolor': 'white'}
    )
    plt.title('Income Distribution by Category')
    plt.tight_layout()
    plt.show()

def losses_distribution_by_category(loss_df):
    losses_by_category = loss_df.groupby('category_name')['loss_rate'].sum().reset_index()
    plt.figure(figsize=(8, 8))
    plt.pie(
        losses_by_category['loss_rate'],
        labels=losses_by_category['category_name'],
        autopct='%1.1f%%',
        startangle=140,
        wedgeprops={'edgecolor': 'white'}
    )
    plt.title('Distribution of Losses by Category')
    plt.tight_layout()
    plt.show()