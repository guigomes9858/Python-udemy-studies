"""03 - Automação: ler um arquivo CSV e resumir os dados.

Roda sem dependências externas. Cria um CSV de exemplo
na primeira execução, se o arquivo não existir.
"""

import csv
from collections import Counter
from pathlib import Path

ARQUIVO = Path(__file__).with_name("vendas_exemplo.csv")

EXEMPLO = """produto,quantidade,valor
Teclado,2,149.90
Mouse,5,79.90
Monitor,1,899.00
"""

if not ARQUIVO.exists():
    ARQUIVO.write_text(EXEMPLO, encoding="utf-8")
    print(f"Arquivo de exemplo criado: {ARQUIVO.name}")

total_itens = 0
total_valor = 0.0
produtos = Counter()

with open(ARQUIVO, newline="", encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        quantidade = int(linha["quantidade"])
        valor = float(linha["valor"])
        total_itens += quantidade
        total_valor += quantidade * valor
        produtos[linha["produto"]] += quantidade

print(f"Produtos diferentes: {len(produtos)}")
print(f"Itens vendidos: {total_itens}")
print(f"Valor total: R$ {total_valor:,.2f}")
print("Mais vendido:", produtos.most_common(1)[0][0])
