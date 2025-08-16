import matplotlib.pyplot as plt
import seaborn as sns

def plot_correlation_matrix(sales_df):
    numeric_cols = sales_df.select_dtypes(include=['float64', 'int64']).columns
    corr_matrix = sales_df[numeric_cols].corr()
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
    plt.title('Correlation Matrix of Numeric Variables')
    plt.tight_layout()
    plt.show()
