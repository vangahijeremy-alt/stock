laListe = (list(range(2,21,2)))
print(f"voici la liste{laListe}")
print("et voila le resulat apres multiplication")
for i in range(len(laListe)-1 ):
    produit = laListe[i]*laListe[i+1]
    print(f"{i+1} {produit}")
input("")