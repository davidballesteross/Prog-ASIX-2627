def demanar_numero(missatge):
    """Pide un número; si el usuario escribe texto, devuelve 0."""
    try:
        return float(input(missatge))
    except ValueError:
        print("⚠️ Error: Has introducido un texto, se usará 0 por defecto")
        return 0.0


def calcular(a, b, operacio):
    """Devuelve el resultado de la operación o None si no es válida."""
    if operacio == "+":
        return a + b
    elif operacio == "-":
        return a - b
    elif operacio == "*":
        return a * b
    elif operacio == "/":
        if b == 0:
            print("⚠️ Error: No se puede dividir entre 0")
            return None
        return a / b
    else:
        print("⚠️ Error: Operación no válida")
        return None


def main():
    print("=== CALCULADORA BÁSICA ===")
    num1 = demanar_numero("Introduce el primer número: ")
    num2 = demanar_numero("Introduce el segundo número: ")

    print("\nOperaciones disponibles: +  -  *  /")
    operacio = input("¿Qué operación quieres hacer? ").strip()

    resultat = calcular(num1, num2, operacio)
    if resultat is not None:
        print(f"\nResultado: {num1} {operacio} {num2} = {resultat}")


main()