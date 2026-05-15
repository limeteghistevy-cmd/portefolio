nom1=input("entrez le nom du 1er produit :")
prix1=float(input("entrez le prix du 1er produit: "))

nom2=input("entrez le nom du 2ème produit :")
prix2=float(input("entrez le prix du 2ème produit: "))

nom3=input("entrez le nom du 3ème produit :")
prix3=float(input("entrez le prix du 3ème produit: "))

nom4=input("entrez le nom du 4ème produit :")
prix4=float(input("entrez le prix du 4ème produit: "))

nom5=input("entrez le nom du 5ème produit :")
prix5=float(input("entrez le prix du 5ème produit: "))

PHT= prix1+prix2+prix3+prix4+prix5

TVA1=prix1*0.18
TVA2=prix2*0.18
TVA3=prix3*0.18
TVA4=prix4*0.18
TVA5=prix5*0.18

cadd1=TVA1*0.05
cadd2=TVA2*0.05
cadd3=TVA3*0.05
cadd4=TVA4*0.05
cadd5=TVA5*0.05

TTC1=prix1+TVA1+cadd1
TTC2=prix2+TVA2+cadd2
TTC3=prix3+TVA3+cadd3
TTC4=prix4+TVA4+cadd4
TTC5=prix5+TVA5+cadd5

if TTC1>=50000:
    TTC1=TTC1*0.10
else:
 TTC1=TTC1    

if TTC2>=50000:
    TTC2=TTC2*0.10
else:
 TTC2=TTC2    

if TTC3>=50000:
    TTC3=TTC3*0.10
else:
 TTC3=TTC3    

if TTC4>=50000:
    TTC4=TTC4*0.10
else:
 TTC4=TTC4    

if TTC5>=50000:
    TTC5=TTC5*0.10
else:
 TTC5=TTC5    

print(nom1)
print(TVA1)
print(TTC1)

print(nom2)
print(TVA2)
print(TTC2)

print(nom3)
print(TVA3)
print(TTC3)

print(nom4)
print(TVA4)
print(TTC4)

print(nom5)
print(TVA5)
print(TTC5)
