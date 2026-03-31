
compra = float(input("Quanto deu sua compra?\n"))

if compra >= 500:

    print(f"Então sua compra terá um desconto de 20%! O total ficou R${compra - compra*0.20}")

elif compra < 500 and compra >= 200:

    print(f"Então sua compra terá um desconto de 10%! O total ficou R${compra - compra*0.10}")

else:

    print(f"Sua compra não terá desconto, o total ficou R${compra}")

