import pandas as pd

df_car_price = pd.read_csv('Data\car_price_dataset.csv')
print(df_car_price.sample(10))