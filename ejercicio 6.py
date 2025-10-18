import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import random


np.random.seed(49)
hor = np.arange(1, 21)
pun = 2.5 * hor + np.random.normal(0, 5, size=hor.shape)


df = pd.DataFrame({'Hora': hor, 'Pun': pun})
print(df)


n = len(df)
sumHor, sumPun = df['Hora'].sum(), df['Pun'].sum()
sumPro = (df['Hora']*df['Pun']).sum()
sumCua = (df['Hora']**2).sum()


print("Suma Hora:", sumHor)
print("Suma Pun:", sumPun)
print("Suma Hor x Pun:", sumPro)
print("Suma Hor^2:", sumCua)


pendiente = round((n*sumPro - sumHor*sumPun) / (n*sumCua - sumHor**2), 2)
corte = round((sumPun - pendiente*sumHor) / n, 2)
df['Pre'] = round(pendiente*df['Hora'] + corte, 2)


print("Pendiente: ", pendiente)
print("Corte: ", corte)


#Este bloque fue una donacion de mi buen amigo ChatGPT
plt.scatter(df['Hora'], df['Pun'], color='green')
plt.plot(df['Hora'], df['Pre'], color='purple')
plt.title('Grafico de la regresion lineal')
plt.xlabel('Horas de estudio')
plt.ylabel('Puntuación')
plt.show()