import matplotlib.pyplot as plt
import seaborn as sns

def plot_income_violin_by_category(sales_df, theme):
    plt.figure(figsize=(10, 6))
    sns.violinplot(x='category_name', y='unit_selling_price(DH/kg)', data=sales_df, palette=theme)
    plt.title('Income Distribution by Category (Violin Plot)')
    plt.xlabel('Category')
    plt.ylabel('Unit Selling Price (DH/kg)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
