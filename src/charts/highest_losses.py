import matplotlib.pyplot as plt

def plot_highest_losses(loss_df, theme):
    products_with_the_highest_losses = loss_df.groupby(by=['item_code','item_name'])['loss_rate'].sum().reset_index(name='sum_loss_rate').sort_values(by='sum_loss_rate',ascending=False).head(10)
    plt.figure(figsize=(6, 6))
    plt.bar('item_name','sum_loss_rate',data=products_with_the_highest_losses,color=theme[2])
    plt.plot('item_name','sum_loss_rate',data=products_with_the_highest_losses,marker='d',color=theme[3])
    plt.title('Products with the highest losses')
    plt.xlabel('Product')
    plt.ylabel('Loss rate')
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()
