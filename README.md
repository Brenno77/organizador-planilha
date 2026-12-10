
# Automatizador de Planilhas

Script em Python que limpa uma planilha de vendas bagunçada e gera uma planilha pronta para análise.

Ele padroniza datas, valores, categorias e produtos, remove linhas incompletas e duplicadas e ordena por data.

---

## O que faz

- Padroniza os nomes das colunas
- Converte datas para um único formato
- Converte valores como `R$ 89,90` para número
- Padroniza categorias e produtos
- Remove linhas incompletas
- Remove linhas duplicadas
- Ordena por data

---

## Exemplo

- Entrada: 22 linhas em `dados/vendas_baguncadas.xlsx`
- Saída: 18 linhas limpas em `saida/vendas_limpa.xlsx`

---

## Tecnologias

- Python
- pandas
- openpyxl
