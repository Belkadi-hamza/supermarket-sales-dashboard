import matplotlib.pyplot as plt

def plot_most_profitable_products(sales_df, theme):
    most_profitable_products = sales_df.groupby(by=['item_name','item_code'])['unit_selling_price(DH/kg)'].sum().reset_index(name='unit_selling_price(DH/kg)').sort_values(by='unit_selling_price(DH/kg)',ascending=False).head(10)
    plt.figure(figsize=(6, 6))
    plt.bar('item_name','unit_selling_price(DH/kg)',data=most_profitable_products,color=theme[2])
    plt.plot('item_name','unit_selling_price(DH/kg)',data=most_profitable_products,marker='d',color=theme[3])
    plt.title('Most profitable products')
    plt.xlabel('Product')
    plt.ylabel('Profit values (DH/KG)')
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()
