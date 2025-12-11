print("2/A")
import random


""" A.	Írasson ki a konzolra dollár jelel ($) elválasztva 12 számból álló véletlen számsorozatot [-10,1000] zárt intervallumon a mintának megfelelően!  """
def masidik_feladat():
    print("2/B")
    lista = [] #üres lista
    print("2/C")
    i = 0 #iduló érték
    while i < 12: #addig fut ciklus ami i kisebb mint 12 
      szam =  random.randint(-10, 1000) #szám generálás
      lista.append(szam) # véletlen szám hozzadásza a listában
      print(szam, end="$") #szám utáni kiírása
    return lista  #lista visszadása


def paratlanok_szama(lista): 
    print("2/D")
    i = 0
    psz=0 # páratlan számok darabszámát tárolja el változóban
    while i < len(lista): # addig megyük el ami nem érünk el a lista végére
        if lista[i] % 2==1: #listának aktuális páratlan száma
            psz+=1 #növeljűk a páratlan számokat
        i += 1 # lépjük következő elemre
    return psz #vissza adjuk  a páratlan számot

def konzol_kiir(psz):
    print("2/E")
    i = 0
    # kiírjuk kapott értéket konzolra
    print(psz)


def fajlba_kiir(psz):
    print("2/F")
    f = open("eredmeny.txt", "w", encoding="UTF-8")  # megnyitjuk fájlt írásra ami UTF-8 írjuk meg
    f.write(psz)#psz szövegként kell átalakítani
    f.close()# Fájl bezárása