kume1={1,2,3,4,5,6}
print(type(kume1))
print(len(kume1))
print(kume1)
print("-"*20)
kume2={1,2,3,4,5,5,6,6,7,7}
print("iki künmenin kesişimi",kume1.intersection(kume2))
print("iki kümenin birleşimi",kume1.union(kume2))
print("küme1 in küme2 den farkı",kume1.difference(kume2))
print("küme1 küme2 nin altkümesimi",kume1.issubset(kume2))
print("küme1 küme2 yi kapsıyormu",kume1.issuperset(kume2))
