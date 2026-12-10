def inicialitzar(pokidex):
    # Afegim 3 pokis d'exemple (llista de diccionaris)
    pokidex.extend([
        {"nom": "Barbasoul", "numero": "001", "tipus": "Planta", "vida": 120, "atac": 100,
         "habilitats": [{"nom": "Impactfuet", "cost": 10, "descripcio": "Ataca tres vegades"}]},
        {"nom": "Flamander", "numero": "004", "tipus": "Foc", "vida": 110, "atac": 115,
         "habilitats": [{"nom": "Flamarada", "cost": 15, "descripcio": "Crema l'enemic"}]},
        {"nom": "Esquirtel", "numero": "007", "tipus": "Aigua", "vida": 130, "atac": 95,
         "habilitats": [{"nom": "Raig bombolla", "cost": 10, "descripcio": "Llança aigua"}]}
    ])

def mostrar_menu():
    print("\n1. Inserir | 2. Llistar | 3. Cercar | 4. Eliminar | 5. Sortir")

def demanar_opcio():
    opcio = input("Opció (1-5): ")
    while opcio not in ["1", "2", "3", "4", "5"]:
        opcio = input("Incorrecte. Tria (1-5): ")
    return opcio

def demanar_dades():
    nom = input("Nom: ")
    num = input("Número: ")
    tipus = input("Tipus: ")
    vida = int(input("Vida: "))
    atac = int(input("Atac: "))
    
    # Demanem les habilitats
    habilitats = []
    for i in range(int(input("Quantes habilitats té? "))):
        habilitats.append({
            "nom": input("Nom habilitat: "),
            "cost": int(input("Cost: ")),
            "descripcio": input("Descripció: ")
        })
        
    return {"nom": nom, "numero": num, "tipus": tipus, "vida": vida, "atac": atac, "habilitats": habilitats}

def inserir_poki(pokidex):
    nou = demanar_dades()
    pokidex.append(nou)
    print(f"S'ha afegit un {nou['nom']}")

def mostrar_poki(poki):
    print("-" * 40)
    print(f"Nom: {poki['nom']} | Nº: {poki['numero']} | Tipus: {poki['tipus']}")
    print(f"Vida: {poki['vida']} | Atac: {poki['atac']}")
    print("Habilitats:")
    for h in poki["habilitats"]:
        print(f" - {h['nom']} (Cost {h['cost']}): {h['descripcio']}")

def llistar(pokidex):
    for p in pokidex:
        mostrar_poki(p)

def cercar(pokidex, nom):
    for p in pokidex:
        if p["nom"].lower() == nom.lower():
            mostrar_poki(p)
            return # Parem la funció perquè ja l'hem trobat
    print("No s'ha trobat.")

def eliminar(pokidex, nom):
    for p in pokidex:
        if p["nom"].lower() == nom.lower():
            pokidex.remove(p)
            print("Eliminat!")
            return
    print("No s'ha trobat.")

# --- PROGRAMA PRINCIPAL ---
pokidex = []
inicialitzar(pokidex)

opcio = ""
while opcio != "5":
    mostrar_menu()
    opcio = demanar_opcio()
    if opcio == "1": inserir_poki(pokidex)
    elif opcio == "2": llistar(pokidex)
    elif opcio == "3": cercar(pokidex, input("Nom a cercar: "))
    elif opcio == "4": eliminar(pokidex, input("Nom a eliminar: "))