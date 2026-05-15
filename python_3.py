pg=0
ppt=0

nb1,nb2,nb3=map(float,input("Veuillez entrer trois nombres: ").split())

if nb1>nb2>nb3 :
    pg= pg+nb1
    ppt= ppt+nb3

elif nb1>nb3>nb2:
     pg= pg+nb1
     ppt= ppt+nb2

elif  nb2>nb3>nb1:
    pg= pg+nb2
    ppt= ppt+nb1

elif  nb2>nb1>nb3:
    pg= pg+nb2
    ppt= ppt+nb3

elif  nb3>nb1>nb2: 
     pg= pg+nb3
     ppt= ppt+nb2  
else:
     pg= pg+nb3
     ppt= ppt+nb1  

print(f"le plus grand nombre est: {pg}")
print(f"le plus petit nombre est: {ppt} ")