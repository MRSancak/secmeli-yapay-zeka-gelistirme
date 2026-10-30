#Kümeler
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

#if elif else
not1 = int(input("1. sınav: "))
not2 = int(input("2. sınav: "))
sozlu1 = int(input("1. sözlü: "))
sozlu2 = int(input("2. sözlü: "))

ortalama= (not1+not2+sozlu1+sozlu2)/4
print("ortalamanız", ortalama)

if ortalama>= 85:
    print("taktir")
elif ortalama>= 70:
    print("teşekkür")
elif ortalama>=50:
    print("geçti")
else: 
    print("kaldı")
  #for döngüsü
for i in range(10):
    print(i,end=" ")
for j in range(3,20):
    print(j,end=" ")
for k in range(5,50,3):
    print(k,end=" ")

hafta = ["pazartesi","salı","çarşamba","perşembe","cuma","cumartesi","pazar"]
print(hafta)
for gun in hafta:
    print(gun,end=" ")

#metodlar
def selam():
    print("Merhaba")
    print("selam")
    print("naber")
selam()
