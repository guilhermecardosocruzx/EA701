import matplotlib.pyplot as plt
import re

# Caminho do arquivo de dados
filename = 'log.txt'

# Listas para armazenar os dados extraídos
temperaturas = []
pressoes = []
umidades = []

# Expressão regular para extrair os valores do formato da sua linha:
# Temp: 26.59°C | Press: 945.15 hPa | Umid: 0.00%
pattern = re.compile(r'Temp:\s*([\d\.]+)°C\s*\|\s*Press:\s*([\d\.]+)\s*hPa\s*\|\s*Umid:\s*([\d\.]+)%')

with open(filename, 'r') as f:
    for line in f:
        match = pattern.search(line)
        if match:
            temp = float(match.group(1))
            press = float(match.group(2))
            umid = float(match.group(3))
            temperaturas.append(temp)
            pressoes.append(press)
            umidades.append(umid)

# Verifica se tem dados para plotar
if not temperaturas:
    print("Nenhum dado válido encontrado em", filename)
    exit(1)

# Criar gráficos
plt.figure(figsize=(12, 8))

plt.subplot(3, 1, 1)
plt.plot(temperaturas, label='Temperatura (°C)', color='red')
plt.ylabel('°C')
plt.legend()
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(pressoes, label='Pressão (hPa)', color='blue')
plt.ylabel('hPa')
plt.legend()
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(umidades, label='Umidade (%)', color='green')
plt.ylabel('%')
plt.legend()
plt.grid(True)

plt.xlabel('Leitura (índice)')
plt.suptitle('Dados do sensor BME280')
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()
