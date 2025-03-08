import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import fetch_california_housing

cal_housing_data = fetch_california_housing()
plot_x = cal_housing_data.data
plot_y = cal_housing_data.target

features = cal_housing_data.feature_names

total_rooms = plot_x[:, features.index('AveRooms')]
house_value = plot_y * 10000

plt.figure(figsize=(10,8))
plt.bar(total_rooms, house_value)
plt.title('Total Rooms vs House Value')
plt.xlabel('Total Rooms (Average)')
plt.ylabel('House Value ($)')
plt.grid(True)
plt.show()
