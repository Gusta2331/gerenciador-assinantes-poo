from assinante import Assinante
from plataforma import PlataformaStreaming

plataforma = PlataformaStreaming()

while True:
    print("\n" + "=" * 50)
    print("====           PLATAFORMA STREAMING           ====")
    print("=" * 50)
    print("1 - Cadastrar novo assinante")
    print("2 - Listar assinantes")
    print("3 - Cancelar assinatura")
    print("4 - Adicionar novo plano")
    print("5 - Sair do sistema")
    print("-" * 49)

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":

        print("\n" + "=" * 49)
        print("====          CADASTRO DE ASSINANTE          ====")
        print("=" * 49)

        nome = input("Digite o nome do titular: ").strip()

        if not nome:
            print("O nome não pode ficar vazio.")
            continue

        print("\nPlanos disponíveis:")

        for id_plano, nome_plano in plataforma.PLANOS.items():
            print(f"{id_plano} - {nome_plano}")

        try:
            escolha = int(input("Escolha o plano: "))
        except ValueError:
            print("Digite um número válido.")
            continue

        if escolha not in plataforma.PLANOS:
            print("Plano inválido.")
            continue

        plano = plataforma.PLANOS[escolha]

        senha = input("Digite a senha: ")

        if not senha:
            print("A senha não pode ficar vazia.")
            continue

        assinante = Assinante(nome, plano, senha)

        plataforma.cadastrar_assinante(assinante)

        print("\nAssinante cadastrado com sucesso!")
        print(f"ID da conta: {assinante.id_conta}")
        print(f"Plano: {assinante.plano}")

    elif opcao == "2":

        print("\n" + "=" * 49)
        print("====           LISTA DE ASSINANTES           ====")
        print("=" * 49)

        plataforma.listar_assinantes()

    elif opcao == "3":

        print("\n" + "=" * 49)
        print("====           CANCELAR ASSINATURA           ====")
        print("=" * 50)

        try:
            id_conta = int(input("Digite o ID da conta: "))
        except ValueError:
            print("Digite um ID válido.")
            continue

        plataforma.cancelar_assinatura(id_conta)
        
    elif opcao == "4":

        print("\n" + "=" * 50)
        print("====           ADICIONAR NOVO PLANO           ====")
        print("=" * 50)

        nome_plano = input("Digite o nome do novo plano: ").strip()

        resultado = plataforma.adicionar_plano(nome_plano)

        if resultado is False:
            print("Não foi possível adicionar o plano.")
            print("O nome pode estar vazio ou já existir.")
        else:
            print("\nPlano adicionado com sucesso!")
            print(f"ID do plano: {resultado}")
            print(f"Nome: {nome_plano}")

    elif opcao == "5":

        print("\n" + "=" * 49)
        print("====             RELATÓRIO FINAL             ====")
        print("=" * 49)

        print(f"Total de assinantes ativos: {len(plataforma.assinantes)}")

        if plataforma.assinantes:

            print("\nAssinantes ativos:")

            for assinante in plataforma.assinantes:
                print(assinante.exibir_dados())
        else:
            print("Nenhum assinante ativo.")

        print("\nSistema encerrado.")
        print("-" * 49)

        break
    else:

        print("\nOpção inválida. Tente novamente.")