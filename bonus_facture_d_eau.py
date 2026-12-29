volume= float(input("volume en m3 : "))
if volume <= 0 :
    print("erreur!")
elif volume <= 6:
    prix = volume * 2
    print(f"prix à payer est : {prix : .2f}")
elif volume <= 20:
    prix = volume * 2 + (volume - 6) * 5
    print(f"prix à payer est : {prix : .2f}")
else:
    prix = 6 * 2 + 14 * 5 + (volume - 20) * 8
    print(f"prix à payer est : {prix : .2f}")




    



