val ="*"
for i in range(1,11):
    espace = " "*(10-i)
    etoile = val *(2*i-1)#pour avoir aue les impairs
    print(f"{i:<2} {espace}{etoile}")
input("")