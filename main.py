
from gerenciador_demandas import (
    cadastrar_demanda,
    listar_demandas,
    buscar_demanda,
    atualizar_status,
    excluir_demanda,
    filtrar_por_prioridade
)

from integracoes_api import (
    consultar_cep,
    consultar_cotacao_dolar
)

from utils import (
    exibir_cabecalho,
    formatar_cep
)


def exibir_menu():
    print("\n========== MENU TECHFLOW CORE ==========")
    print("1 - Cadastrar demanda")
    print("2 - Listar demandas")
    print("3 - Buscar demanda")
    print("4 - Atualizar status")
    print("5 - Excluir demanda")
    print("6 - Consultar CEP")
    print("7 - Consultar cotação do dólar")
    print("8 - Filtrar por prioridade")
    print("9 - Sair")
    print("========================================")


def obter_cotacao():
    """Consulta a API ou solicita a cotação manualmente."""

    cotacao = consultar_cotacao_dolar()

    if cotacao is None:
        print("\nAPI indisponível. Será utilizada uma cotação manual.")
        cotacao = float(
            input("Digite a cotação atual do dólar em reais: ")
            .replace(",", ".")
        )

    if cotacao <= 0:
        raise ValueError("A cotação precisa ser maior que zero.")

    return cotacao


def executar():
    while True:
        try:
            exibir_cabecalho("TECHFLOW CORE")
            exibir_menu()

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                print("\n--- CADASTRAR DEMANDA ---")

                identificador = input("ID da demanda: ").strip()
                titulo = input("Título: ").strip()
                responsavel = input("Responsável: ").strip()

                prioridade = input(
                    "Prioridade (baixa, normal, alta, urgente): "
                ).strip().lower()

                cep = formatar_cep(input("CEP: ").strip())
                cidade = input("Cidade: ").strip()

                valor_brl = float(
                    input("Valor estimado em reais (R$): ")
                    .replace(",", ".")
                )

                if valor_brl < 0:
                    raise ValueError("O valor não pode ser negativo.")

                cadastrar_demanda(
                    identificador,
                    titulo,
                    responsavel,
                    prioridade,
                    cep,
                    cidade,
                    valor_brl
                )

                try:
                    cotacao = obter_cotacao()
                    valor_usd = valor_brl / cotacao

                    print("\n--- CONVERSÃO DE VALORES ---")
                    print(f"Valor em reais: R$ {valor_brl:.2f}")
                    print(f"Cotação utilizada: R$ {cotacao:.4f}")
                    print(f"Valor em dólares: US$ {valor_usd:.2f}")

                except Exception as erro:
                    print(f"Não foi possível realizar a conversão: {erro}")

            elif opcao == "2":
                print("\n--- LISTA DE DEMANDAS ---")
                listar_demandas()

            elif opcao == "3":
                identificador = input("Digite o ID da demanda: ").strip()
                buscar_demanda(identificador)

            elif opcao == "4":
                identificador = input("ID da demanda: ").strip()
                novo_status = input("Novo status: ").strip()
                atualizar_status(identificador, novo_status)

            elif opcao == "5":
                identificador = input(
                    "ID da demanda que deseja excluir: "
                ).strip()
                excluir_demanda(identificador)

            elif opcao == "6":
                cep = formatar_cep(input("Digite o CEP: ").strip())
                resultado = consultar_cep(cep)

                if resultado:
                    print("\n--- DADOS DO ENDEREÇO ---")
                    print(resultado)
                else:
                    print("CEP não encontrado ou serviço indisponível.")

            elif opcao == "7":
                print("\n--- COTAÇÃO DO DÓLAR ---")
                cotacao = obter_cotacao()
                print(f"Cotação utilizada: R$ {cotacao:.4f}")

            elif opcao == "8":
                prioridade = input(
                    "Digite a prioridade (baixa, normal, alta, urgente): "
                ).strip().lower()

                filtrar_por_prioridade(prioridade)

            elif opcao == "9":
                print("\nEncerrando o TechFlow Core. Até mais!")
                break

            else:
                print("\nOpção inválida! Digite um número de 1 a 9.")

        except ValueError as erro:
            print(f"\nValor inválido: {erro}")

        except Exception as erro:
            print(f"\nOcorreu um erro: {erro}")

        input("\nPressione Enter para voltar ao menu...")


if __name__ == "__main__":
    executar()
