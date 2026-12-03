def numero_a_text(num):
    dies = ["Dilluns", "Dimarts", "Dimecres", "Dijous", "Divendres", "Dissabte", "Diumenge"]
    if 1 <= num <= 7:
        return dies[num - 1]
    else:
        return "Error: dia no vàlid"

def text_a_numero(text):
    dies = ["dilluns", "dimarts", "dimecres", "dijous", "divendres", "dissabte", "diumenge"]
    text = text.strip().lower()
    if text in dies:
        return dies.index(text) + 1
    else:
        return "Error: dia no vàlid"

print("1. Interià a Stringerià")
print("2. Stringerià a Interià")
opcio = input("Tria una opció (1 o 2): ").strip()

if opcio == "1":
    entrada = input("Introdueix un número (1-7): ").strip()
    if entrada.isdigit():
        print("Traducció:", numero_a_text(int(entrada)))
    else:
        print("Error: has d'introduir un número")

elif opcio == "2":
    dia_text = input("Introdueix el dia en text: ")
    print("Traducció:", text_a_numero(dia_text))

else:
    print("Opció incorrecta")