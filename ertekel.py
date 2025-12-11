lista = []
def elso_feladat(lista):
    print("1/A")
    i = 0
    etel = input("Étel neve: ")
    rendelo = input("Étel rendelőjének neve: ")
    ertekeles = int(input("Értékelés: "))
    print("1/B")
    if i < 0:
        print("Az értékelés nem lehet negatív!")
    
    elif i < 5:
        print("Köszönjük az értékelést")

    else:
        print("5 pont feletti értékelés nem elfogadható!")