
import random

pc = random.choice(["Pedra", "Papel", "Tesoura"])

player = input("Escolha entre pedra, papel ou tesoura\n").capitalize()

print(f"Player escolheu {player}")
print(f"Robo escolheu {pc}")

if player == pc:
    
    print("Deu um empate!")

elif (player == "Pedra" and pc == "Tesoura") or (player == "Tesoura" and pc == "Papel") or (player == "Pedra" and pc == "Tesoura"):

    print("Você ganhou!!!")

elif (player not in ["Pedra", "Papel", "Tesoura"]):
      
      print("Jogada inválida, tente novamente!")

else:

    print("Você perdeu!")

