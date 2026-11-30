import csv
import json

# BLOCO 1: lê o JSON com a meta de faturamento e o orçamento de despesas.
with open("configuracao.json", "r", encoding="utf-8") as arquivo:
    metas = json.load(arquivo)

# BLOCO 2: prepara os acumuladores que serão atualizados durante a leitura do CSV.
total_faturamento = 0.0
total_unidades = 0
quantidade_registros = 0
unidades_por_produto = {}

# BLOCO 3: percorre cada registro de venda e calcula seu valor.
with open("vendas.csv", "r", encoding="utf-8", newline="") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")

    for linha in leitor:
        produto = linha["produto"]
        quantidade = int(linha["quantidade"])
        preco_unitario = float(linha["preco_unitario"])

        valor_da_venda = quantidade * preco_unitario
        total_faturamento += valor_da_venda
        total_unidades += quantidade
        quantidade_registros += 1

        # Soma as unidades vendidas de cada produto ao longo dos registros.
        if produto not in unidades_por_produto:
            unidades_por_produto[produto] = 0

        unidades_por_produto[produto] += quantidade

