
ano = int(input("Em que ano estamos?\n"))

if (ano%4 == 0 and ano%100 != 0) or (ano%400 == 0):

    print("Este ano é um ano bissexto")

else:

    print("Este ano é um ano normal")

