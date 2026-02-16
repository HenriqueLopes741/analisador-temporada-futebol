from analise import classificar

def maior_sequencia(jogos, tipo):
    atual = 0
    maior = 0

    for j in jogos:
        if classificar(j) == tipo:
            atual += 1
            maior = max(maior, atual)
        else:
            atual = 0

    return maior
