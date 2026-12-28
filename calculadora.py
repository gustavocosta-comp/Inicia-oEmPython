senha: int = 1234
while True:
    senha_digitada: int = int(input("Digite a senha de 4 digitos: "))
    if senha_digitada != 1234:
        print("senha está incorreta")
    else:
        print("senha correta!")
        break 

idade = int(input("Digite a sua idade: "))

if idade < 18:
    print("Acesso negado!")
else:
    print("Acesso permitido!")

opcao = 0

while opcao != 5:

    print ("escolha uma operação: ")
    print ("1 - soma")
    print ("2 - subtracao")
    print ("3 - multiplicaçao")
    print ("4 - divisao!")
    print ("5 - sair")

    opcao = int((input("digite uma operaçao: ")))
  
    if opcao == 1:
         n1 =int(input("Digite um numero: "))
         n2 =float(input("digite outro numero: "))
         print ("soma:  ", n1 + n2)
    elif opcao == 2:
         n1 =int(input("Digite um numero: "))
         n2 =float(input("digite outro numero: "))
         print ("subtraçao: ", n1 - n2)
    elif opcao == 3:
         n1 =int(input("Digite um numero: "))
         n2 =float(input("digite outro numero: "))
         print ("multiplicacao: ", n1 * n2)
    elif opcao ==4:
         n1 =int(input("Digite um numero: "))
         n2 =float(input("digite outro numero: "))
         if n2 != 0:
            print ("divisao: ", n1 / n2)
         else:
            print ("Não é possível dividir por zero")
    elif opcao == 5:
        print("Encerrando a calculadora!")
    else:
        print ("opcao inavalida")
 
