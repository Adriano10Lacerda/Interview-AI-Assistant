def mostrar_menu():
    print("=" * 45)
    print("    Interview AI Assistant")
    print("=" * 45)
    print()

    print("1 - Iniciar Tradução")
    print("2 - Configurações")
    print("3 - Histórico")
    print("4 - Sobre")
    print("5 - Sair")
    print()


def iniciar_traducao():
    print("\nVocê escolheu Iniciar Tradução.")


def configuracoes():
    print("\nVocê escolheu Configurações.")


def historico():
    print("\nVocê escolheu Histórico.")


def sobre():
    print("\nVocê escolheu Sobre.")


def processar_opcao(opcao):
    if opcao == "1":
        iniciar_traducao()

    elif opcao == "2":
        configuracoes()

    elif opcao == "3":
        historico()

    elif opcao == "4":
        sobre()

    elif opcao == "5":
        print("\nEncerrando o programa...")

    else:
        print("\nOpção Inválida!")


def main():
    opcao = "0"

    while opcao != "5":
        mostrar_menu()

        opcao = input("Escolha uma opção: ")

        processar_opcao(opcao)


if __name__ == "__main__":
    main()