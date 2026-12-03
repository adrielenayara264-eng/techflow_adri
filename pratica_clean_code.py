
# Constantes de prazo em dias
PRAZO_URGENTE = 1
PRAZO_ALTO = 2
PRAZO_NORMAL = 5
PRAZO_BAIXO = 10


def calcular_prazo(prioridade):
    """Calcula o prazo conforme a prioridade do chamado."""
    prioridade = prioridade.lower().strip()

    if prioridade == "urgente":
        return PRAZO_URGENTE
    elif prioridade == "alta":
        return PRAZO_ALTO
    elif prioridade == "normal":
        return PRAZO_NORMAL
    elif prioridade == "baixa":
        return PRAZO_BAIXO
    else:
        return None


def exibir_prazos():
    """Exibe os prazos das diferentes prioridades."""
    prioridades = ["urgente", "alta", "normal", "baixa"]

    for prioridade in prioridades:
        prazo = calcular_prazo(prioridade)
        print(f"{prioridade.capitalize()}: {prazo} dia(s)")


exibir_prazos()
