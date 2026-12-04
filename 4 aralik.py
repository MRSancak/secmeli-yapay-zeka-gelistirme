import pandas as pd
data=pd.read_excel("Ogrenci.xlsx")
print(data)
print(data.info)
print(data.descrip)

data=pd.read_cvs("iris.cvs")
print(data)
