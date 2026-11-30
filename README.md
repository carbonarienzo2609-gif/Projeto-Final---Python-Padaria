# Análise de Vendas — Padaria Pão Quentinho

## Contexto
A Padaria Pão Quentinho é uma empresa fictícia que vende pães, bebidas, salgados e bolos. O programa analisa as vendas de outubro de 2026.

## Arquivos do projeto
- `vendas.csv`: contém os registros de vendas.
- `configuracao.json`: contém o nome da loja, período, meta de faturamento e orçamento de despesas.
- `analise_vendas.py`: lê os arquivos CSV e JSON e calcula os indicadores.
- `README.md`: apresenta o projeto e explica como executá-lo.

## Análises realizadas
O programa calcula o valor de cada venda, o faturamento total, as unidades vendidas, a quantidade de registros, a média por registro, o produto com maior quantidade vendida, o percentual de atingimento da meta e o saldo após o orçamento de despesas.

## Como executar
Mantenha os três arquivos (`vendas.csv`, `configuracao.json` e `analise_vendas.py`) na mesma pasta. Com o Python 3 instalado, execute no terminal:

```bash
python analise_vendas.py
```

O programa utiliza os módulos `csv` e `json` da biblioteca padrão do Python.
