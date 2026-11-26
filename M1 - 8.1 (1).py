jogos = int(input("Número de jogos: "))
vitorias = int(input("Número de vitórias: "))
empates = int(input("Número de empates: "))

pontos_possiveis = jogos * 3
pontos_obtidos = (vitorias * 3) + empates

if vitorias > jogos / 2:
    print("Muito bom, campanha positiva")
else:
    print("Campanha negativa")

print("Pontos possíveis:", pontos_possiveis)
print("Pontos obtidos:", pontos_obtidos)
