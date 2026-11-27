#execute ESTE ARQUIVO AQUI
from dadoshospital import carregar_dados, salvar_dados
from pacientes import cadastrar_paciente, atualizar_paciente, remover_paciente
from medicos import cadastrar_medico, atualizar_medico, remover_medico
from consultas import agendar_consulta, cancelar_consulta
from relatorios import listar_pacientes, listar_medicos, listar_consultas, ranking_medicos

dados = carregar_dados()


def menu_crud(titulo, cadastrar, atualizar, remover, listar):
    while True:
        print(f"\n--- {titulo} ---")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Remover")
        print("0 - Voltar")

        sub = input("Escolha: ")

        if sub == "1":
            cadastrar(dados)
            salvar_dados(dados)
        elif sub == "2":
            listar(dados)
        elif sub == "3":
            atualizar(dados)
            salvar_dados(dados)
        elif sub == "4":
            remover(dados)
            salvar_dados(dados)
        elif sub == "0":
            break
        else:
            print("Opção inválida.")


while True:
    print("\n=== HOSPITAL ===")
    print("1 - Pacientes")
    print("2 - Médicos")
    print("3 - Consultas")
    print("4 - Relatórios")
    print("0 - Salvar e Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        menu_crud("PACIENTES", cadastrar_paciente, atualizar_paciente, remover_paciente, listar_pacientes)

    elif opcao == "2":
        menu_crud("MÉDICOS", cadastrar_medico, atualizar_medico, remover_medico, listar_medicos)

    elif opcao == "3":
        while True:
            print("\n--- CONSULTAS ---")
            print("1 - Agendar")
            print("2 - Listar")
            print("3 - Cancelar")
            print("0 - Voltar")

            sub = input("Escolha: ")

            if sub == "1":
                agendar_consulta(dados)
                salvar_dados(dados)
            elif sub == "2":
                listar_consultas(dados)
            elif sub == "3":
                cancelar_consulta(dados)
                salvar_dados(dados)
            elif sub == "0":
                break
            else:
                print("Opção inválida.")

    elif opcao == "4":
        while True:
            print("\n--- RELATÓRIOS ---")
            print("1 - Listar pacientes")
            print("2 - Listar médicos")
            print("3 - Listar consultas")
            print("4 - Ranking de médicos")
            print("0 - Voltar")

            sub = input("Escolha: ")

            if sub == "1":
                listar_pacientes(dados)
            elif sub == "2":
                listar_medicos(dados)
            elif sub == "3":
                listar_consultas(dados)
            elif sub == "4":
                ranking_medicos(dados)
            elif sub == "0":
                break
            else:
                print("Opção inválida.")

    elif opcao == "0":
        salvar_dados(dados)
        print("Saindo...")
        break

    else:
        print("Opção inválida.")
