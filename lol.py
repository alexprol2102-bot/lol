import pandas as pd
url = 'titanic.csv'
df = pd.read_csv(url)
print(df.info())


med = df['Age'].median()
df['Age'] = df['Age'].fillna(med)
df['FamilySize'] = df['Parch'] + df['SibSp']+1
