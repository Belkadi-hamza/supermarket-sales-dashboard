import matplotlib.pyplot as plt
import squarify

def plot_sales_treemap(sales_df, theme):
    sales_treemap = sales_df.groupby('category_name')['quantity_sold'].sum().reset_index()
    labels = sales_treemap['category_name']
    sizes = sales_treemap['quantity_sold']
    plt.figure(figsize=(12, 8))
    squarify.plot(sizes=sizes, label=labels, color=theme * (len(sizes) // len(theme) + 1), alpha=0.8, pad=True)
    plt.title('Sales Breakdown by Category (Treemap)')
    plt.axis('off')
    plt.tight_layout()
    plt.show()
