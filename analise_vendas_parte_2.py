# BLOCO 4: calcula a média por registro e identifica o produto mais vendido.
if quantidade_registros > 0:
    media_por_venda = total_faturamento / quantidade_registros
else:
    media_por_venda = 0

produto_mais_vendido = "Nenhum registro"
maior_quantidade = 0

for produto, quantidade in unidades_por_produto.items():
    if quantidade > maior_quantidade:
        maior_quantidade = quantidade
        produto_mais_vendido = produto

# BLOCO 5: compara o faturamento com a meta e calcula o saldo após despesas.
meta_faturamento = metas["meta_faturamento"]
orcamento_despesas = metas["orcamento_despesas"]

if meta_faturamento > 0:
    percentual_da_meta = (total_faturamento / meta_faturamento) * 100
else:
    percentual_da_meta = 0

saldo_apos_orcamento = total_faturamento - orcamento_despesas

# BLOCO 6: mostra os resultados para apoiar a análise administrativa.
print("\\nRESUMO DAS VENDAS")
print(f"Loja: {metas['loja']}")
print(f"Período: {metas['periodo']}")
print(f"Faturamento total: R$ {total_faturamento:.2f}")
print(f"Unidades vendidas: {total_unidades}")
print(f"Registros de venda: {quantidade_registros}")
print(f"Faturamento médio por registro: R$ {media_por_venda:.2f}")
print(f"Produto com mais unidades vendidas: {produto_mais_vendido} ({maior_quantidade} unidades)")
print(f"Meta de faturamento: R$ {meta_faturamento:.2f}")
print(f"Meta atingida: {percentual_da_meta:.1f}%")
print(f"Orçamento previsto para despesas: R$ {orcamento_despesas:.2f}")
print(f"Saldo após o orçamento de despesas: R$ {saldo_apos_orcamento:.2f}")

if total_faturamento >= meta_faturamento:
    print("Situação: meta alcançada.")
else:
    print("Situação: meta não alcançada.")
