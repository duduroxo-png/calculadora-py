def calcular(a, b, operacao):
    if operacao == "+":
        return a + b
    elif operacao == "-":
        return a - b
    elif operacao == "*":
        return a * b
    elif operacao == "/":
        if b == 0:
            raise ValueError("Divisao por zero nao e permitida")
        return a / b
    else:
        raise ValueError(f"Operacao desconhecida: {operacao}")
