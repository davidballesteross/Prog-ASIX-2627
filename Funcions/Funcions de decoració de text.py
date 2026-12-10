VERMELL = "\033[91m"
VERD    = "\033[92m"
GROC    = "\033[93m"
BLAU    = "\033[94m"
MORAT   = "\033[95m"
CIAN    = "\033[96m"
BLANC   = "\033[97m"
NEGRE   = "\033[30m"
RESET   = "\033[0m"

ESTIL_NEGRETA   = "\033[1m"
ESTIL_CURSIVA   = "\033[3m"
ESTIL_SUBRRALLA = "\033[4m"

COLORS = {
    "vermell": VERMELL,
    "verd":    VERD,
    "groc":    GROC,
    "blau":    BLAU,
    "morat":   MORAT,
    "cian":    CIAN,
    "blanc":   BLANC,
    "negre":   NEGRE,
}

ESTILS = {
    "negreta":   ESTIL_NEGRETA,
    "cursiva":   ESTIL_CURSIVA,
    "subrralla": ESTIL_SUBRRALLA,
}

def vermell(text):
    return VERMELL + text + RESET

def verd(text):
    return VERD + text + RESET

def groc(text):
    return GROC + text + RESET

def blau(text):
    return BLAU + text + RESET

def color(text, color):
    if color in COLORS:
        return COLORS[color] + text + RESET
    return text

def negreta(text):
    return ESTIL_NEGRETA + text + RESET

def cursiva(text):
    return ESTIL_CURSIVA + text + RESET

def subrralla(text):
    return ESTIL_SUBRRALLA + text + RESET

def estil(text, estil):
    if estil in ESTILS:
        return ESTILS[estil] + text + RESET
    return text

print(vermell("Hola en vermell"))
print(verd("Hola en verd"))
print(groc("Hola en groc"))
print(blau("Hola en blau"))

print(color("Això és groc", "groc"))
print(color("Això és morat", "morat"))
print(color("Això no canvia de color", "rosa"))

print(negreta(vermell("Negreta i vermell")))
print(cursiva(blau("Cursiva i blau")))
print(subrralla(groc("Subrrallat i groc")))
print(negreta(cursiva(verd("Negreta, cursiva i verd"))))

print(estil("Negreta amb estil()", "negreta"))
print(estil("Cursiva amb estil()", "cursiva"))
print(estil("Subrrallat amb estil()", "subrralla"))