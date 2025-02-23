import sklearn
import numpy as np
import scipy as sp
import pandas  as pd

print(sklearn.__version__)
print(np.__version__)
print(sp.__version__)
from sklearn.datasets import load_breast_cancer
breast_cancer_dataset = load_breast_cancer()
df_features = pd.DataFrame(breast_cancer_dataset.data, columns=breast_cancer_dataset.feature_names)
df_target = pd.DataFrame(breast_cancer_dataset.target, columns=["cancer"])
df = pd.concat([df_features, df_target], axis=1)
print(df.head)