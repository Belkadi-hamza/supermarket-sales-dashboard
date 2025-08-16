import matplotlib.pyplot as plt

def plot_best_selling_products(sales_df, theme):
    best_selling_products = sales_df.groupby(by=['item_name','item_code'])['quantity_sold'].sum().reset_index(name='quantity_sold').sort_values(by='quantity_sold',ascending=False).head(10)
    plt.figure(figsize=(6, 6))
    plt.bar('item_name','quantity_sold',data=best_selling_products,color=theme[2])
    plt.plot('item_name','quantity_sold',data=best_selling_products,marker='d',color=theme[3])
    plt.title('Best-selling products')
    plt.xlabel('Product')
    plt.ylabel('Quantity sold')
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.legend()
    plt.show()
