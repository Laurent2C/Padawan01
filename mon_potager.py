# Petit exercice pour comprendre Git et GitHub
import json
import datetime as dt

tot_ventes = 0.0

def ouvrir_json(path ):
    with open(path, 'r', encoding="utf-8") as fic:
        dic = json.load(fic)
    return dic

def ecrire_json(dic, path ):
    with open(path, 'w', encoding="utf-8") as fic:
        json.dump(dic, fic, ensure_ascii = False, indent=4)
        
def write_list_as_json(liste : list[dict], path ):
    json_str = json.dumps(liste)
    with open(path, 'w', encoding="utf-8") as fic:
        json.dump(json_str, fic, ensure_ascii = False,indent=4)

def calcule_total(ventes):
    tot = 0.0
    for v in ventes.values():
        tot += v
    return tot

def afficher_inventaire(inventaire):
    print("Inventaire:")
    for fruit, qte in inventaire.items():
        print(f"- {fruit.capitalize()}: {qte} unités")
        
def recolter(inventaire: list[str], ledger:list[dict], fruit: str, qte: int) -> None:    
    rec = {}
    rec["time_stamp"] = dt.datetime.now().isoformat()
    rec["action"] = "recolte"
    rec["fruit"] = fruit
    rec["qte"] = qte
    rec["mtt"] = 0.0
    rec["stock initial"] = inventaire.get(fruit,0)
    inventaire[fruit] = inventaire.get(fruit,0) + qte
    print(f"Recolte {qte} {fruit} supplémentaires")
    rec["stock final"] = inventaire.get(fruit,0)
    ledger.append(rec)
    
    
def vendre(inventaire: list[str],  ventes: list[float],ledger:list[dict],fruit: str, qte: int, pu: float) -> None:
    global tot_ventes
    rec = {}
    rec["time_stamp"] = dt.datetime.now().isoformat()
    rec["fruit"] = fruit
    rec["stock initial"] = inventaire.get(fruit,0)
    if inventaire.get(fruit,0) > qte and qte > 0:
        inventaire[fruit] -=  qte
        ventes[fruit] = ventes.get(fruit, 0.0) + pu * qte
        tot_ventes += pu * qte       
        print(f"Vendu {qte} {fruit}, {pu} euros par unité, soit {pu * qte} euros - Reste {inventaire[fruit]} unités - Ventes totales : {tot_ventes}")
        rec["action"] = "vente complète"
        rec["qte"] = qte      
        rec["mtt"] = pu * qte       
    else:
        rec["action"] = "vente bloquee"
        rec["qte"] = 0 
        rec["mtt"] = 0.0
        print(f"{inventaire.get(fruit,0)} {fruit} disponible(s), impossible de vendre {qte} unités.")
    rec["stock final"] = inventaire.get(fruit,0)
    ledger.append(rec)

if __name__ == "__main__":
    liste1 = [{"nom": "lambert", "prenom": "jean", "age":20 },{"nom": "martin", "prenom": "michel", "age":30}]
    liste2 = ['un', 'deux', 'trois']

    inventaire = ouvrir_json("data/inventaire.json")
    ventes =  ouvrir_json("data/ventes.json")
    ledger =  list(ouvrir_json("data/ledger.json"))
    print(ledger)
    tot_ventes = calcule_total(ventes)
    afficher_inventaire(inventaire)
    recolter(inventaire, ledger,'ananas', 10)
    recolter(inventaire, ledger, 'bananes', 5)
    vendre(inventaire, ventes,ledger,  'bananes', 10, 0.3)
    vendre(inventaire, ventes, ledger,'ananas', 20, 0.5)

    ecrire_json(inventaire, "data/inventaire.json")
    ecrire_json(ventes, "data/ventes.json")

    #write_list_as_json(ledger, "data/ledger.json")
    #print(ledger)
    with open("data/ledger.json", 'w', encoding="utf-8") as fic:
        json.dump(ledger, fic, ensure_ascii = False, indent = 4)
