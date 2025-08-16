import streamlit as st
from charts import sales, income, losses, category

def main():
    st.title("Supermarket Sales Dashboard")
    
    st.sidebar.header("Navigation")
    options = ["Sales", "Income", "Losses", "Category"]
    choice = st.sidebar.selectbox("Select a chart to view", options)

    if choice == "Sales":
        sales.display_sales_charts()

    import pandas as pd
    from charts.best_selling import plot_best_selling_products
    from charts.most_profitable import plot_most_profitable_products
    from charts.highest_losses import plot_highest_losses
    from charts.discounts import plot_sales_with_or_without_discounts, plot_discount_vs_quantity_sold
    from charts.monthly import plot_monthly_sales, plot_monthly_income, plot_sales_vs_losses_monthly
    from charts.prices_evolution import plot_prices_evolution
    from charts.correlation import plot_correlation_matrix
    from charts.sales_by_time import plot_sales_by_weekday_month
    from charts.category import plot_sales_breakdown_by_category, plot_income_distribution_by_category
    from charts.losses import plot_distribution_of_losses_by_category
    from charts.discount_effect import plot_discount_effect_on_quantity_sold
    from charts.income_violin import plot_income_violin_by_category
    from charts.income_cumulative import plot_cumulative_income_by_category
    from charts.treemap import plot_sales_treemap

    sales_df = pd.read_csv("../data/processed/sales.csv")
    wholesale_df = pd.read_csv("../data/processed/wholesale.csv")
    loss_df = pd.read_csv("../data/processed/loss.csv")

    theme = [
        '#FF6969', '#FFF5E0', '#C70039', '#141E46',
        '#FFB6B9', '#FAE3D9', '#BBDED6', '#8AC6D1',
        '#FFD700', '#ADFF2F', '#40E0D0', '#9370DB'
    ]

    sales_df['datetime'] = pd.to_datetime(sales_df['datetime'])
    wholesale_df['date'] = pd.to_datetime(wholesale_df['date'])

    plot_best_selling_products(sales_df, theme)
    plot_most_profitable_products(sales_df, theme)
    plot_highest_losses(loss_df, theme)
    plot_sales_with_or_without_discounts(sales_df, theme)
    plot_discount_vs_quantity_sold(sales_df, theme)
    plot_monthly_sales(sales_df, theme)
    plot_monthly_income(sales_df, theme)
    plot_sales_vs_losses_monthly(sales_df, theme)
    plot_prices_evolution(sales_df)
    plot_correlation_matrix(sales_df)
    plot_sales_by_weekday_month(sales_df, theme)
    plot_sales_breakdown_by_category(sales_df, theme)
    plot_income_distribution_by_category(sales_df, theme)
    plot_distribution_of_losses_by_category(loss_df, theme)
    plot_discount_effect_on_quantity_sold(sales_df, theme)
    plot_income_violin_by_category(sales_df, theme)
    plot_cumulative_income_by_category(sales_df)
    plot_sales_treemap(sales_df, theme)