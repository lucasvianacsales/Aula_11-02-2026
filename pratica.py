import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame(
    {
        "Bimestre": ["Primeiro", "Segundo", "Terceiro", "Quarto"],
        "nota_matematica": [9.8, 7.5, 8.7, 8.5],
        "nota_quimica": [6.5, 7.3, 9.8, 9.7]
    }
)

plt.plot(df["Bimestre"], df["nota_matematica"], color='red', marker='o', label='nota_matematica')
plt.plot(df["Bimestre"], df["nota_quimica"], color='blue',marker='*', label='nota_quimica')
plt.title("Bimestre/nota")
plt.xlabel("Bimestre")
plt.ylabel("nota")
plt.legend()
plt.show()