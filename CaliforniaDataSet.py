import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sb

from sklearn.datasets import fetch_california_housing
california_housing = fetch_california_housing()
print(california_housing.feature_names[0:9])
cal_housing_df = pd.DataFrame(california_housing.data, columns=['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms', 'Population', 'AveOccup', 'Latitude', 'Longitude'])
cal_housing_df.dropna()
print(cal_housing_df.sample(15))
print("*********************************************************************************************************************************************")
print(cal_housing_df.describe())