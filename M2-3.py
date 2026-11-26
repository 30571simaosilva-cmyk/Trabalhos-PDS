import os 
os.system("cls")

def CalcularRetangulo(comprimento, largura):
    area = comprimento * largura
    perimetro = 2 * (comprimento + largura)
    return area, perimetro


# Programa principal
comprimento = float(input("Introduza o comprimento: "))
largura = float(input("Introduza a largura: "))

area, perimetro = CalcularRetangulo(comprimento, largura)

print(f"\nÁrea: {area}")
print(f"Perímetro: {perimetro}")
