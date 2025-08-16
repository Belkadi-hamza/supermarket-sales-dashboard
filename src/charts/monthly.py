import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def plot_monthly_sales(sales_df, theme):
    monthly_sales = sales_df[sales_df['sale_or_return']=='sale'].groupby(sales_df['datetime'].dt.month)['quantity_sold'].sum().reset_index(name='quantity_sold')
    plt.figure(figsize=(6, 6))
    plt.plot('datetime','quantity_sold',data=monthly_sales,marker='o',color=theme[3])
    plt.title('Evolution of monthly sales')
    plt.xlabel('Month')
    plt.ylabel('Quantity sold')
    plt.tight_layout()
    plt.show()

def plot_monthly_income(sales_df, theme):
    monthly_income = sales_df.groupby(sales_df['datetime'].dt.month)['unit_selling_price(DH/kg)'].sum().reset_index(name='income(DH)')
    plt.figure(figsize=(6, 6))
    plt.plot('datetime','income(DH)',data=monthly_income,marker='o',color=theme[3])
    plt.title('Evolution of monthly sales')
    plt.xlabel('Month')
    plt.ylabel('Income')
    plt.tight_layout()
    plt.show()

def plot_sales_vs_losses_monthly(sales_df, theme):
    monthly_sales = sales_df[sales_df['sale_or_return'] == 'sale'].groupby(sales_df['datetime'].dt.month)['quantity_sold'].sum().reset_index(name='Sales (kg)')
    monthly_losses = sales_df[sales_df['sale_or_return'] == 'return'].groupby(sales_df['datetime'].dt.month)['quantity_sold'].sum().abs().reset_index(name='Losses (kg)')
    monthly_summary = pd.merge(monthly_sales, monthly_losses, on='datetime', how='outer').fillna(0)
    sns.set(style="whitegrid", palette="muted", font_scale=1.1)
    plt.figure(figsize=(6, 6))
    sns.lineplot(x=monthly_summary['datetime'].astype(str), y=monthly_summary['Sales (kg)'], marker='o', label='Sales (kg)', color=theme[3])
    sns.lineplot(x=monthly_summary['datetime'].astype(str), y=monthly_summary['Losses (kg)'], marker='o', label='Losses (kg)', color=theme[2])
    plt.title('Monthly Sales vs. Losses')
    plt.xlabel('Month')
    plt.ylabel('Quantity (kg)')
    plt.legend()
    plt.tight_layout()
    plt.show()
