print("Calculadora básica (escribe 'salir' para terminar)")

while True:
    a = input("Primer número: ")
    if a == "salir":
        break
    op = input("Operación (+, -, *, /, ^): ")
    b = input("Segundo número: ")

    try:
        a, b = float(a), float(b)
    except ValueError:
        print("Número inválido\n")
        continue

    if op == "+":
        print("Resultado:", a + b)
    elif op == "-":
        print("Resultado:", a - b)
    elif op == "*":
        print("Resultado:", a * b)
    elif op == "/":
        print("Resultado:", a / b if b != 0 else "No se puede dividir entre 0")
    elif op == "^":
        print("Resultado:", a ** b)
    else:
        print("Operación inválida")
    print()
