#menu do banco
def cabecalho():
    print (f""""
                |---------------------------|
                |        nat's bank         |
                |---------------------------|
                |💲 1. Depositar            |
                |💰 2. Sacar                |  
                |🔎 3. Ver saldo            | 
                |❌ 4. Sair                 | 
                |---------------------------|
           
 """)
    opção = input("Escolha uma opção: ")
    
    
    #função para chamar a opção escchamar_opção(opção)
    while True:
        if opção == "1":
            valor = float(input("Digite o valor a ser depositado: R$ "))
            depositar(valor)
        elif opção == "2":
            valor = float(input("qual valor você deseja sacar?"))1
        elif opção == "3":
            print(f"Seu saldo atual é de R$ {saldo:.2f}")
        elif opção == "4":
            print("Obrigado por usar o nat's bank. Até logo!")
        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")

    
    

saldo = 5.5


def depositar (valor):
    global saldo 
    if valor <= 0:
        print ("valor inválido para depósito")
    else:
        saldo += valor
        print (f"depósito de R$ {valor:.2f} realizado com sucesso, seu novo saldo é de R$ {saldo:.2f}")

#ponto de entrada do programa
if __name__ == "__main__":    
    while True:
        cabecalho()
        