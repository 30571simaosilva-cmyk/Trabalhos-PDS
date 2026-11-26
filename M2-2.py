import os 
os.system("cls")

def CalcularPrecoFinal(preco, desconto):
    valor_desconto = (preco * desconto / 100)
    preco_final = preco - valor_desconto
    return preco_final

preço = float(input("Introduza o preço do produto: "))
desconto = float(input("Introduza a percentagem de desconto: "))

preço_final = CalcularPrecoFinal(preço, desconto)

print(f"O preço final é: {preço_final} €")