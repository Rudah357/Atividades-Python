
import random

tentativas_precisou = 0
tentativas = 7
secreto = random.randint(1, 100)

while True:

    palpite = int(input(f"Digite um número: número de tentativas = {tentativas}\n"))

    tentativas -= 1
    tentativas_precisou += 1

    if tentativas == 0:

        print("Você perdeu!\n")
        print(f"O número secreto era: {secreto}")
        break

    elif palpite == secreto:

        print("PARABÉNS!!! VOCÊ ACERTOU O NÙMERO!!!\n")
        print(f"Número de tentativas que precisou: {tentativas_precisou}")
        break

    elif palpite < secreto:

        print("Dica: O número é MAIOR!")

    else:

        print("Dica: O número é MENOR!")
