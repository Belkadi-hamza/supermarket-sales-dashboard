import matplotlib.pyplot as plt
import seaborn as sns

def plot_sales_with_or_without_discounts(sales_df, theme):
    sales_with_or_without_discounts = (sales_df['discount'].value_counts(normalize=True)*100).reset_index(name='sales')
    plt.figure(figsize=(6, 6))
    bars = plt.bar('discount', 'sales', data=sales_with_or_without_discounts, color=theme[2])
    plt.gca().bar_label(bars, fmt='%.1f', label_type='edge', padding=3)
    plt.title('Sales with/without discounts')
    plt.xlabel('Discount')
    plt.ylabel('Sales')
    plt.tight_layout()
    plt.show()

def plot_discount_vs_quantity_sold(sales_df, theme):
    discount_summary = sales_df.groupby('discount')['quantity_sold'].sum().reset_index()
    plt.figure(figsize=(8, 5))
    sns.barplot(x='discount', y='quantity_sold', data=discount_summary, palette=theme[2:])
    plt.title('Quantity Sold by Discount')
    plt.xlabel('Discount')
    plt.ylabel('Total Quantity Sold')
    plt.tight_layout()
    plt.show()
