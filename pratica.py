import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame(
    {
        "Bimestre": ["Primeiro", "Segundo", "Terceiro", "Quarto"],
        "Nota_Matematica": [5, 7, 8, 9],
        "Nota_Quimica": [6, 4, 5, 0]
    }
)

plt.plot(df["Bimestre"], df["Nota_Matematica"], color='red', marker='o', label='nota_matematica')
plt.plot(df["Bimestre"], df["Nota_Quimica"], color='blue',marker='*', label='nota_quimica', linestyle=':')
plt.title("Bimestre/nota")
plt.xlabel("Bimestre")
plt.ylabel("nota")
plt.legend()
plt.grid()
plt.yticks([0,1,2,3,4,5,6,7,8,9])
plt.show()