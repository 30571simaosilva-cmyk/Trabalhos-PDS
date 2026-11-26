import random

# Gerar um número aleatório entre 1 e 100
numero_secreto = random.randint(1, 100)

# Contador de tentativas
tentativas = 0

print("=== JOGO DE ADIVINHAR O NÚMERO ===")
print("Tente adivinhar o número entre 1 e 100!")

while True:
    numero = int(input("Introduza um número: "))
    tentativas += 1

    if numero < numero_secreto:
        print("O número secreto é MAIOR!")

    elif numero > numero_secreto:
        print("O número secreto é MENOR!")

    else:
        print("\nParabéns! Acertou no número!")
        print("FIM DE JOGO!")
        print("Número de tentativas:", tentativas)
        break