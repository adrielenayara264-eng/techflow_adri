
import os


def limpar_tela():
    """Limpa a tela do terminal."""
    os.system("cls" if os.name == "nt" else "clear")


def exibir_cabecalho(titulo):
    """Exibe um cabeçalho organizado."""
    print("=" * 40)
    print(titulo.center(40))
    print("=" * 40)


def validar_texto(texto):
    """Verifica se um texto não está vazio."""
    return bool(texto and texto.strip())


def validar_prioridade(prioridade):
    """Verifica se a prioridade é válida."""
    prioridades = ["urgente", "alta", "normal", "baixa"]
    return prioridade.lower().strip() in prioridades


def formatar_cep(cep):
    """Remove caracteres não numéricos do CEP."""
    cep = "".join(caractere for caractere in cep
                  if caractere.isdigit())

    if len(cep) != 8:
        return None

    return cep
