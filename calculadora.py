senha: int = 1234
while True:
    senha_digitada: int = int(input("Digite a senha de 4 digitos: "))
    if senha_digitada != 1234:
        print("senha está incorreta")
    else:
        print("senha correta!")
        break 
1234

idade = int(input("Digite a sua idade: "))

if idade >= 18:
    print("vc é maior de idade")
else:
    print("vc é menor de idade")

n1 =int(input("Digite um numero: "))
n2 =float(input("digite outro numero: "))

if n2!= 0:
    print ("divisão: ", n1 / n2)
else:
    print ("Não é possível dividir por zero")


print ("escolha uma operação: ")
print ("1 - soma")
print ("2 - subtracao")
print ("3 - multiplicaçao")
print ("4 - divisao!")

opcao = int((input("digite uma operaçao: ")))

if opcao == 1:
    print ("soma:  ", n1 + n2)
elif opcao == 2:
    print ("subtraçao: ", n1 - n2)
elif opcao == 3:
    print ("multiplicacao: ", n1 * n2)
elif opcao ==4:
    if n2 != 0:
        print ("divisao: ", n1 / n2)
    else:
        print ("Não é possível dividir por zero")
else:
    print ("opcao inavalida")
