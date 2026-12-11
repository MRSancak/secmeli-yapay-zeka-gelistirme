#Tür Dönüşümleri
import pandas as pd
import numpy as np
liste=[1,2,3,4,5]
print(type(liste))
print(len(liste))

liste_np = np.array(liste)
print(type(liste_np))
print(len(liste_np))

liste_pd= pd.array(liste)
print(type(liste_pd))
print(len(liste_pd))

import seaborn as sns
data = sns.load_dataset('iris')
print(data)
print(data.head())
print(data.head(10))
print(data.tail())
print(data.tail(7))
print(data.info)
print(data.describe)
print(data.isnull().sum())
print("veri boyutu",data.shape)
