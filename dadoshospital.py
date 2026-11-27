import json
import os

ARQUIVO = "dados.json"

def carregar_dados():
    if not os.path.exists(ARQUIVO):
        dados = {"pacientes": [], "medicos": [], "consultas": []}
        salvar_dados(dados)
        return dados

    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar_dados(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)
