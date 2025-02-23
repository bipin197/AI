import sklearn
import numpy as np
import pandas as pd

from sklearn.datasets import load_iris
iris_data = load_iris()
# print(iris_data.DESCR)
print(iris_data.data)
# iris_df = pd.DataFrame(iris_data.data, columns=iris_data.feature_names)
# iris_df['species'] = iris_data.target
# iris_df['species'] = iris_df['species'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})
# print(iris_df.tail())