import os
os. system("cls")

soma= 0

for i in range(1, 8):
    nota = int(input(f"Nota do aluno {i}: "))

    if nota >= 10:
        positivas += 1

print("Número de classificações positivas:", positivas) 