import math
import matplotlib.pyplot as plt

# PARÂMETROS DO MODELO
# ------------------------

R0 = 0.5 # chuva média
R1 = 0.4 # variação da chuva
omega = 2 * math.pi / 24 # ciclo de 24 horas

k = 0.15 # taxa de dispersão
c = 1 # fator de proporcionalidade

# FUNÇÕES
# ------------------------

def chuva(t):
    return max(0, R0 + R1 * math.sin(omega * t))

def deposicao(t):
    return c * chuva(t) * math.exp(-k * t)

# SIMULAÇÃO
# ------------------------

tempo = []
deposicoes = []

for t in range(49):
    tempo.append(t)
    deposicoes.append(deposicao(t))

# PRINT DOS RESULTADOS
# ------------------------

print("Tempo(h) | Deposição")

for t, d in zip(tempo, deposicoes):
    print(f"{t:2d} | {d:.4f}")

# GRÁFICO
# ------------------------

plt.figure(figsize=(10,5))

print(tempo)
print(deposicoes)

plt.plot(
tempo,
deposicoes,
marker='o'
)

plt.title("Deposição de Microplásticos ao Longo do Tempo")

plt.xlabel("Tempo (horas)")

plt.ylabel("Taxa de Deposição")

plt.grid(True)

plt.show() 
