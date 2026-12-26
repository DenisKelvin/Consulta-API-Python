import requests as rd
import pandas as pd
def funcao():
    api = "https://brasilapi.com.br/api/ibge/uf/v1"

    filtros = {"limit":100}
    resposta = rd.get(api, params=filtros)

    if resposta.status_code == 200:
        print("Sucesso")
        return  resposta.json()
    else:
        print(f"erro: {resposta.status_code}")
        return None

requisicao = funcao()

if requisicao is not None:
    table = pd.DataFrame(requisicao)
    table.to_excel("testeAPI.xlsx", index=False)
    print("planilha salva!")
