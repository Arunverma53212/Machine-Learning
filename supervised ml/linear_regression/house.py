import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("HousePricePrediction.csv")
df.isnull().sum()



df['Exterior1st']=df['Exterior1st'].fillna(df['Exterior1st'].mode()[0], inplace=True)
df['BsmtFinSF2']=df['BsmtFinSF2'].fillna(df['BsmtFinSF2'].mode()[0], inplace=True)
df['TotalBsmtSF']=df['TotalBsmtSF'].fillna(df['TotalBsmtSF'].mode()[0], inplace=True)
df['MSZoning'].isnull().sum()
df['Exterior1st'].isnull().sum()
df['BsmtFinSF2'].isnull().sum()

df.isnull().sum()


