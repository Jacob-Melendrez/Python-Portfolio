import numpy as np 
import pandas as pd

dataframe = pd.read_csv('train.csv')

dataframe.head(25)

dataframe['Age'].mean()
dataframe['Age'].max()
dataframe['Age'].min()
dataframe['Age'].std()

dataframe['Pclass'].value_counts()

dataframe.describe()

dataframe[(dataframe['Age'] > 60) & (dataframe['Pclass'] == 3)]

dataframe['2023_Fare'] = dataframe['Fare'] * 146.14
dataframe

dataframe.iloc[1][3]

