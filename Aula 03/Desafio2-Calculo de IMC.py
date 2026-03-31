
peso = float(input("Quanto você pesa?\n"))

altura = float(input("Qual sua altura?\n"))

imc = (peso/(altura**2))

imc = round(imc,1)

print(f"Seu IMC é de {imc}")

if imc < 18.5:

    print("Abaixo do peso")

elif imc >= 18.5 and imc <= 24.9:

    print("Peso normal")

elif imc >= 25 and imc < 29.9:

    print("Excesso de peso")

else:

    print("Obesidade!")

