
user_r = "Rudah"
senha_r = "9357"

user = input("User: ")
senha = input("Senha: ")

acesso = (user == user_r) and (senha == senha_r)
 
print(f"Acesso liberado? {acesso}") 
