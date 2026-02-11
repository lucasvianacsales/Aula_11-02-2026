import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame(
    {
        "Bimestre": ["Primeiro", "Segundo", "Terceiro", "Quarto"],
        "Nota_Matematica": [5, 7, 8, 9],
        "Nota_Quimica": [6, 4, 5, 7]
    }
)

plt.plot(df["Bimestre"], df["Nota_Matematica"], marker='o', label='Nota_Matematica')
plt.plot(df["Bimestre"], df["Nota_Quimica"], marker='*', linestyle=':', label='Nota_Quimica')

plt.title("Bimestre/nota")
plt.xlabel("Bimestre")
plt.ylabel("nota")

plt.ylim(0, 12)
plt.yticks(range(0, 11))

plt.legend()
plt.grid()
plt.show()