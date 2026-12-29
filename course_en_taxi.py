prix = float(input("prix au compteur :"))
heure = int(input("l'heure :"))
if heure < 23 and heure > 0 and prix > 0: 
    if heure <=20 and heure >= 6:
        prix_payer = prix * 1.5
        print("prix à payer est", prix_payer)
    else:
        print("prix a payer :", prix)
else:
   print("erreur")
    

