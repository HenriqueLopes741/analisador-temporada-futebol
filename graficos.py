import matplotlib.pyplot as plt
from analise import classificar

def grafico_pontos(jogos):
    pontos = []
    total = 0

    for j in jogos:
        r = classificar(j)
        if r == "V":
            total += 3
        elif r == "E":
            total += 1

        pontos.append(total)

    plt.plot(pontos)
    plt.title("Evolução de Pontos na Temporada")
    plt.xlabel("Jogos")
    plt.ylabel("Pontos")
    plt.show()
