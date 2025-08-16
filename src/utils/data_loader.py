import pandas as pd

def load_sales_data(file_path):
    return pd.read_csv(file_path)

def load_wholesale_data(file_path):
    return pd.read_csv(file_path)

def load_loss_data(file_path):
    return pd.read_csv(file_path)