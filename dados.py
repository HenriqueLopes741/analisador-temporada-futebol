import csv

def ler_jogos(arquivo):
    jogos = []

    with open(arquivo, newline='', encoding="utf-8") as f:
        leitor = csv.DictReader(f)

        for linha in leitor:
            jogos.append({
                "data": linha["data"],
                "local": linha["local"],  # CASA ou FORA
                "adv": linha["adversario"],
                "pro": int(linha["gols_pro"]),
                "contra": int(linha["gols_contra"])
            })

    return jogos
