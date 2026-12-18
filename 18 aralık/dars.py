import pandas as pd
isimler=['sepal light','sepal wind','sepal widght','class','petal lenght']
data= pd.read_csv('iris.data',names=isimler)
print(data)

print(data.head())
print(data.head(10))

print(data.tail())
print(data.tail(7))

print(data.info())
print(data.describe())

print(data.shape)
print(data.isnull().sum())

print(data['petal lenght'])
print(data.iloc[6])
print(data.iloc[-1])
print(data.iloc[0:20])
print(data.iloc[0:5,0:2])