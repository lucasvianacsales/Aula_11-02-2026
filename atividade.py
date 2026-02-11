import pandas as pd

df = pd.read_excel("dados_vendas_brutos_corrigidos.xlsx")

import matplotlib.pyplot as plt

df["valor_venda"] = (df["quantidade"]*df["preco_unitario"])

df["data"] = pd.to_datetime(df["data"], errors="coerce")
df["Mês"] = df["data"].dt.month_name(locale="pt_BR")
df["Dia da semana"] = df["data"].dt.day_name(locale="pt_BR")
# df["mes_ano"] = df["data"].dt.strftime("%m/%Y")
df["Ano"] = df["data"].dt.to_period("M")

# print(df)

# produto_venda = df.groupby("produto").agg(
#     total_venda=("valor_venda", "sum")
# ).reset_index().sort_values("total_venda", ascending=True)

# plt.figure(figsize=(20,5))
# plt.bar(produto_venda["produto"],produto_venda["total_venda"])

# plt.show()

produto_venda = df.groupby("loja").agg(
    total_venda=("valor_venda", "sum")
).reset_index().sort_values("total_venda", ascending=True)

plt.figure(figsize=(12,5))
plt.bar(produto_venda["loja"],produto_venda["total_venda"])

plt.show()