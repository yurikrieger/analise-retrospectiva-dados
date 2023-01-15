**main.py**
```python
import pandas as pd, numpy as np, matplotlib.pyplot as plt

meses = ['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez']
ano1 = np.random.randint(800,2000,12)
ano2 = np.random.randint(900,2500,12)
df = pd.DataFrame({'Mês':meses,'Ano1':ano1,'Ano2':ano2})
df.plot(x='Mês',kind='bar',figsize=(10,5),title='Comparativo Anual')
plt.ylabel('Vendas'); plt.tight_layout(); plt.show()