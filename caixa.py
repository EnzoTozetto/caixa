saldo = 1000.00

while True:

    print("\nCaixa Eletrônico")
    print("1 - Verificar Saldo")
    print("2 - Depositar Dinheiro")
    print("3 - Sacar Dinheiro")
    print("4 - Sair")

    opcao = input("Escolha uma Opção (1-4): ")

    if opcao == "1":

        print(f"Seu saldo é de: R$ {saldo:.2f}")

    elif opcao == "2":

        deposito = float(input("Digite o valor que deseja depositar: R$: "))

        if deposito > 0:

            saldo += deposito

            print(f"Depósito de R$ {deposito:.2f} realizado com sucesso.")

        else:

            print(f"Valor de R$ {deposito:.2f} é inválido.")

    elif opcao == "3":

        saque = float(input("Digite o valor a ser sacado: R$: "))

        if saque > 0 and saque <= saldo:

            saldo -= saque

            print(f"Saque de R$ {saque:.2f} realizado com sucesso.")

        else:

            print("Valor de saque inválido ou saldo insuficiente.")


    elif opcao == "4":

        print("Obrigado por utilizar nosso caixa eletrônico")

        break

    else:

        print("Opção inválida. Tente novamente.")


