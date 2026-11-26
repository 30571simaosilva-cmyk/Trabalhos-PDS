import os 
os.system("cls")

def Media(a, b, c):
    return (a+b+c) / 3


n1 = float(input("Introduza o primeiro número: "))
n2 = float(input("Introduza o segundo número: "))
n3 = float(input("Introduza o terceiro número: "))

resultado = Media(n1, n2, n3)

print("Média =", resultado)