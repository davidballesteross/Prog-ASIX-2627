VERMELL = "\033[91m"
VERD    = "\033[92m"
GROC    = "\033[93m"
BLAU    = "\033[94m"
RESET   = "\033[0m"

NEGRETA   = "\033[1m"
CURSIVA   = "\033[3m"
SUBRATLLA = "\033[4m"


def vermell(text):
    return VERMELL + text + RESET

def verd(text):
    return VERD + text + RESET

def groc(text):
    return GROC + text + RESET

def blau(text):
    return BLAU + text + RESET


def color(text, nom_color):
    if nom_color == "vermell":
        return vermell(text)
    elif nom_color == "verd":
        return verd(text)
    elif nom_color == "groc":
        return groc(text)
    elif nom_color == "blau":
        return blau(text)
    else:
        return text


def negreta(text):
    return NEGRETA + text + RESET

def cursiva(text):
    return CURSIVA + text + RESET

def subrralla(text):
    return SUBRATLLA + text + RESET


def estil(text, nom_estil):
    if nom_estil == "negreta":
        return negreta(text)
    elif nom_estil == "cursiva":
        return cursiva(text)
    elif nom_estil == "subrralla" or nom_estil == "subratllat":
        return subrralla(text)
    else:
        return text


print(vermell("Hola en vermell"))
print(verd("Hola en verd"))
print(color("Hola en groc", "groc"))
print(color("Sense color perquè no existeix", "rosa"))

print(negreta("Text en negreta"))
print(cursiva("Text en cursiva"))
print(subrralla("Text subratllat"))

print(negreta(blau("Text blau i en negreta")))
print(estil(color("Text vermell i cursiva", "vermell"), "cursiva"))

