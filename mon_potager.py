# Petit exercice pour comprendre Git et GitHub
import json

tot_ventes = 0.0

def ouvrir_json(path = "inventaire.json"):
    with open(path, 'r', encoding="utf-8") as fic:
        dic = json.load(fic)
    return dic

def ecrire_json(dic, path = "inventaire.json"):
    with open(path, 'w', encoding="utf-8") as fic:
        json.dump(dic, fic, ensure_ascii = False, indent=4)

def calcule_total(ventes):
    tot = 0.0
    for v in ventes.values():
        tot += v
    return tot

def afficher_inventaire(inventaire):
    print("Inventaire:")
    for fruit, qte in inventaire.items():
        print(f"- {fruit.capitalize()}: {qte} unités")
        
def recolter(inventaire: list[str], fruit: str, qte: int) -> None:
    inventaire[fruit] = inventaire.get(fruit,0) + qte
    print(f"Recolte {qte} {fruit} supplémentaires")

def vendre(inventaire: list[str],  ventes: list[float],fruit: str, qte: int, pu: float) -> None:
    global tot_ventes
    if inventaire.get(fruit,0) > qte and qte > 0:
        inventaire[fruit] -=  qte
        ventes[fruit] = ventes.get(fruit, 0.0) + pu * qte
        tot_ventes += pu * qte       
        print(f"Vendu {qte} {fruit}, {pu} euros par unité, soit {pu * qte} euros - Reste {inventaire[fruit]} unités - Ventes totales : {tot_ventes}")
    else:
        print(f"{inventaire.get(fruit,0)} {fruit} disponible(s), impossible de vendre {qte} unités.")

#afficher_inventaire(inventaire)
inventaire = ouvrir_json("inventaire.json")
ventes =  ouvrir_json("ventes.json")
tot_ventes = calcule_total(ventes)
afficher_inventaire(inventaire)
recolter(inventaire, 'ananas', 10)
recolter(inventaire, 'bananes', 5)
vendre(inventaire, ventes, 'bananes', 10, 0.3)
vendre(inventaire, ventes, 'ananas', 20, 0.5)

ecrire_json(inventaire, "inventaire.json")
ecrire_json(ventes, "ventes.json")