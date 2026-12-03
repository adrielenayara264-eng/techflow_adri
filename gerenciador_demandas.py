
demandas = []


def buscar_demanda_por_id(identificador, exibir=True):
    for demanda in demandas:
        if demanda["id"] == identificador:
            return demanda

    if exibir:
        print("Demanda não encontrada.")

    return None


def cadastrar_demanda(
    identificador,
    titulo,
    responsavel,
    prioridade,
    cep,
    cidade,
    valor_estimado_brl
):
    campos = {
        "ID": identificador,
        "Título": titulo,
        "Responsável": responsavel,
        "Prioridade": prioridade,
        "CEP": cep,
        "Cidade": cidade
    }

    for nome, valor in campos.items():
        if not str(valor).strip():
            raise ValueError(f"O campo {nome} não pode ficar vazio.")

    if buscar_demanda_por_id(identificador, exibir=False):
        raise ValueError("Já existe uma demanda com esse ID.")

    prioridade = prioridade.lower().strip()
    prioridades_validas = ["baixa", "normal", "alta", "urgente"]

    if prioridade not in prioridades_validas:
        raise ValueError("Prioridade inválida.")

    try:
        valor_estimado_brl = float(valor_estimado_brl)
    except (ValueError, TypeError):
        raise ValueError("O valor estimado precisa ser numérico.")

    if valor_estimado_brl < 0:
        raise ValueError("O valor não pode ser negativo.")

    demanda = {
        "id": identificador,
        "titulo": titulo,
        "responsavel": responsavel,
        "prioridade": prioridade,
        "cep": cep,
        "cidade": cidade,
        "valor_estimado_brl": valor_estimado_brl,
        "status": "Pendente"
    }

    demandas.append(demanda)
    print("Demanda cadastrada com sucesso!")


def listar_demandas():
    if not demandas:
        print("Nenhuma demanda cadastrada.")
        return

    for demanda in demandas:
        print("\n------------------------")
        for campo, valor in demanda.items():
            print(f"{campo}: {valor}")


def buscar_demanda(identificador):
    demanda = buscar_demanda_por_id(identificador)

    if demanda:
        for campo, valor in demanda.items():
            print(f"{campo}: {valor}")


def atualizar_status(identificador, novo_status):
    demanda = buscar_demanda_por_id(identificador)

    if demanda:
        if not novo_status.strip():
            raise ValueError("O status não pode ficar vazio.")

        demanda["status"] = novo_status
        print("Status atualizado com sucesso!")


def excluir_demanda(identificador):
    demanda = buscar_demanda_por_id(identificador)

    if demanda:
        demandas.remove(demanda)
        print("Demanda excluída com sucesso!")


def filtrar_por_prioridade(prioridade):
    encontradas = [
        demanda for demanda in demandas
        if demanda["prioridade"] == prioridade.lower().strip()
    ]

    if not encontradas:
        print("Nenhuma demanda encontrada nessa prioridade.")
        return

    for demanda in encontradas:
        print(demanda)
