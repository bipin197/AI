import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('WA_Fn-UseC_-HR-Employee-Attrition.csv')
#print(df.columns)
df_per = df['Department'].value_counts(normalize=True).reset_index()
df_per.columns = ['Department', 'Percentage']
df_per['Percentage'] = df_per['Percentage'].round(4) * 100
print(df_per)

