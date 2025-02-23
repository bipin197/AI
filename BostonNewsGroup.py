import sklearn
import numpy as np
import scipy as sp
import pandas as pd

from sklearn.datasets import load_diabetes
diabetes_dataset = load_diabetes()
print(diabetes_dataset.DESCR)
df_diabetes = pd.DataFrame(diabetes_dataset.data, columns=diabetes_dataset.feature_names)
df_diabetes_target = pd.DataFrame(diabetes_dataset.target, columns=["s6"])
print(df_diabetes.head())
print(df_diabetes_target.head())