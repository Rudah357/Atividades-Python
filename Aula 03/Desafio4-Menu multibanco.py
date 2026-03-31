
saldo = 1000


print(" ===== Opções ======\n")
print(" [1]. Saldo")
print(" [2]. Saque")
print(" [3]. Sair\n")
print(" ===================")

opcao = int(input("Escolha uma opção:\n"))

if opcao == 1:

    print(" ===== Saldo ======\n")
    print(f" R${saldo:.2f}\n")
    print(" ==================")
 
    

elif opcao == 2:

    print(" ===== Saque ======\n")
    saque = float(input("Digite seu saque\n"))
    print(" ==================")

    if saque > saldo:

        print(" ======= Erro ========\n")
        print(" Ocorreu um erro, ")
        print(" tente novamente...\n")
        print(" =====================")


    else:

        print(" ===== Saque ======\n")
        print(f"Saque concluido! ")
        print(f"Novo saldo = {saldo-saque}\n")
        print(" ===================")

elif opcao == 3:

    print("Obrigado por usar nosso banco!!")

else:

    print(" ======= Erro ========\n")
    print(" Ocorreu um erro, ")
    print(" tente novamente...\n")
    print(" =====================")

