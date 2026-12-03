
import urllib.request
import urllib.error
import json

def consultar_cep(cep):
    cep = str(cep).replace("-", "").strip()

    if not cep.isdigit() or len(cep) != 8:
        print("CEP inválido. Digite 8 números.")
        return None

    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        requisicao = urllib.request.Request(
            url,
            headers={"User-Agent": "TechFlowCore/1.0"}
        )

        with urllib.request.urlopen(requisicao, timeout=10) as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))

        if dados.get("erro"):
            print("CEP não encontrado.")
            return None

        return dados

    except urllib.error.URLError as erro:
        print(f"Falha na conexão com o ViaCEP: {erro}")
        return None

    except (TimeoutError, ValueError, KeyError) as erro:
        print(f"Erro ao consultar CEP: {erro}")
        return None

    except OSError as erro:
        print(f"Erro de comunicação com o ViaCEP: {erro}")
        return None

def consultar_cotacao_dolar():
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

    try:
        requisicao = urllib.request.Request(
            url,
            headers={"User-Agent": "TechFlowCore/1.0"}
        )

        with urllib.request.urlopen(requisicao, timeout=10) as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))

        cotacao = dados["USDBRL"]["bid"]

        return float(cotacao)

    except urllib.error.URLError as erro:
        print(f"Falha na conexão com a AwesomeAPI: {erro}")
        return None

    except (TimeoutError, ValueError, KeyError) as erro:
        print(f"Erro ao consultar cotação: {erro}")
        return None

    except OSError as erro:
        print(f"Erro de comunicação com a AwesomeAPI: {erro}")
        return None 