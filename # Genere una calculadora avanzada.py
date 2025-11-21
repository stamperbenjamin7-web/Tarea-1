def pedir_numero(prompt):
    """Pide al usuario un número, maneja excepciones y permite 'salir'."""
    while True:
        entrada = input(prompt)
        if entrada.lower() == "salir":
            return None
        try:
            return float(entrada)
        except ValueError:
            print("❌ Entrada inválida. Por favor ingresa un número.")

def calculadora():
    print("=== Bienvenido a la Calculadora Avanzada ===")
    print("Escribe 'salir' en cualquier momento para terminar.")
    operaciones = {
        "+": "Suma",
        "-": "Resta",
        "*": "Multiplicación",
        "/": "División",
        "%": "Módulo",
        "**": "Potencia"
    }
    ans = 0

    while True:
        print("\nOperaciones disponibles:")
        for op, nombre in operaciones.items():
            print(f"{op} : {nombre}")
        
        n1 = pedir_numero("Ingresa el primer número: ")
        if n1 is None:
            print("👋 Programa terminado.")
            break

        oper = input("Ingresa la operación: ")
        if oper.lower() == "salir":
            print("👋 Programa terminado.")
            break
        if oper not in operaciones:
            print("❌ Operación no válida. Intenta con: +, -, *, /, %, **")
            continue

        n2 = pedir_numero("Ingresa el segundo número: ")
        if n2 is None:
            print("👋 Programa terminado.")
            break

        try:
            if oper == "+":
                resultado = n1 + n2
            elif oper == "-":
                resultado = n1 - n2
            elif oper == "*":
                resultado = n1 * n2
            elif oper == "/":
                if n2 == 0:
                    print("❌ Error: no se puede dividir entre cero.")
                    continue
                resultado = n1 / n2
            elif oper == "%":
                if n2 == 0:
                    print("❌ Error: módulo por cero no permitido.")
                    continue
                resultado = n1 % n2
            elif oper == "**":
                resultado = n1 ** n2

            ans = resultado
            print(f"✅ Resultado: {n1} {oper} {n2} = {resultado}")

        except Exception as e:
            print(f"❌ Ocurrió un error: {e}")

if __name__ == "__main__":
    calculadora()
