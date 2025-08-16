import matplotlib.pyplot as plt
import seaborn as sns

def plot_discount_effect_on_quantity_sold(sales_df, theme):
    plt.figure(figsize=(8, 8))
    sns.boxplot(x='discount', y='quantity_sold', data=sales_df, showfliers=False, palette=theme[2:])
    plt.title('Effect of Discounts on Quantity Sold')
    plt.xlabel('Discount')
    plt.ylabel('Quantity Sold')
    plt.tight_layout()
    plt.show()
