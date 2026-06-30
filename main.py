print("Sistema de verificação de idade")
print("")
nome = input("Digite seu nome: ")
print("")
idade = int(input("Digite sua idade: "))
if idade >= 18:
    print(nome, "é maior de idade.")
else:
    print(nome, "é menor de idade.")