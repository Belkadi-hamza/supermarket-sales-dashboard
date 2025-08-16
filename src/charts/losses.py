import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_losses():
    loss_df = pd.read_csv('../data/processed/loss.csv')
    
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