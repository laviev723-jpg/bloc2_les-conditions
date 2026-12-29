premier_nombre = int(input("premier nombre :"))
deuxieme_nombre = int(input("deuxiéme nombre :"))
if (premier_nombre > 0 and deuxieme_nombre > 0) or premier_nombre < 0 and deuxieme_nombre <0:
 print("produit positif")
elif premier_nombre < 0 and deuxieme_nombre > 0 or premier_nombre > 0 and deuxieme_nombre < 0:
 print("produit negatif")
else:
 print("produit null")
