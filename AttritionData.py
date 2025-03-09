import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('Data\WA_Fn-UseC_-HR-Employee-Attrition.csv')
#print(df.columns)
# df_per = df['Department'].value_counts(normalize=True).reset_index()
# df_per.columns = ['Department', 'Percentage']
# df_per['Percentage'] = df_per['Percentage'].round(4) * 100
# print(df_per)
df_gender = df['Gender'].value_counts(normalize=True).reset_index()
df_gender.columns = ["Gender", 'Percentage']
df_gender['Percentage'] = df_gender['Percentage'].round(4) * 100

plt.bar(df_gender['Gender'], df_gender['Percentage'])
plt.show()

