def CalcularResultados(num1, num2):
    soma = num1 + num2
    produto = num1 * num2
    return soma, produto


# Programa principal
numero1 = int(input("Introduza o primeiro número: "))
numero2 = int(input("Introduza o segundo número: "))

soma, produto = CalcularResultados(numero1, numero2)

print("\nSoma:", soma)
print("Produto:", produto)