def main():
    opcao ="0"  
    while opcao !="5":
      
        print("=" * 45)
        print("    Interview AI Assistant")
        print("=" * 45)
        print()

        print("1 - Iniciar Tradução ")
        print("2 - Configurações")
        print("3 - Histórico")
        print("4 - Sobre")
        print("5 - Sair")
        print()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("\nVocê escolheu Iniciar Tradução. ")

        elif opcao =="2":
            print("\nVocê escolheu Configurações.")

        elif opcao == "3":
            print("\nVocê escolheu Histórico.")  

        elif opcao == "4":
            print("\nVocê escolheu Sobre ")

        elif opcao == "5":
            print("\nEncerrando o programa...")

        else:
            print("\nOpção Inválida!")

if __name__ == "__main__":
    main()              

        

    