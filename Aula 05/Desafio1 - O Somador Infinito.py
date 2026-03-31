
soma = 0

while True:

    num = int(input("Digite um número:\n"))
    
    if num == 0:

        print(f"Processo finalizado, soma de todos os números digitados = {soma}")
        break

    else:

        soma = soma+num
