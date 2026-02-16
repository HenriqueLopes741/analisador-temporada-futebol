def classificar(j):
    if j["pro"] > j["contra"]:
        return "V"
    if j["pro"] < j["contra"]:
        return "D"
    return "E"


def calcular_stats(jogos):
    total = {
        "V": 0, "E": 0, "D": 0,
        "gp": 0, "gc": 0
    }

    casa = {"V":0,"E":0,"D":0}
    fora = {"V":0,"E":0,"D":0}

    for j in jogos:
        r = classificar(j)

        total[r] += 1
        total["gp"] += j["pro"]
        total["gc"] += j["contra"]

        if j["local"] == "CASA":
            casa[r] += 1
        else:
            fora[r] += 1

    jogos_total = len(jogos)
    pontos = total["V"]*3 + total["E"]
    aproveitamento = pontos / (jogos_total*3) * 100

    return total, casa, fora, aproveitamento
