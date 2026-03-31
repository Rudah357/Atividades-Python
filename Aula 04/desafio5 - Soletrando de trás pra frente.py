
palavra = input("Escreva uma palavra:\n")

print(f"Soletrando a palavra: {palavra}")

for letra in palavra[::-1]:

    print(f"{letra}", end=" ")
