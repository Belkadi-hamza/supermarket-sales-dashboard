import matplotlib.pyplot as plt
import seaborn as sns

def plot_prices_evolution(sales_df):
    top_products = sales_df.groupby('item_name')['quantity_sold'].sum().sort_values(ascending=False).head(5).index.tolist()
    filtered_df = sales_df[sales_df['item_name'].isin(top_products)]
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=filtered_df,x='datetime',y='unit_selling_price(DH/kg)',hue='item_name',marker='o')
    plt.title('Evolution of Sales Prices by Product')
    plt.xlabel('Date')
    plt.ylabel('Unit Selling Price (DH/kg)')
    plt.legend()
    plt.tight_layout()
    plt.show()
