from dados import ler_jogos
from analise import calcular_stats, classificar
from sequencias import maior_sequencia
from graficos import grafico_pontos


ARQUIVO = "jogos.csv"


def pausar():
    input("\nPressione ENTER para voltar ao menu...")


def mostrar_resumo(jogos):
    total, casa, fora, aproveitamento = calcular_stats(jogos)

    print("\n===== RESUMO DA TEMPORADA =====")
    print("\n📊 GERAL")
    print(f"Vitórias: {total['V']}")
    print(f"Empates: {total['E']}")
    print(f"Derrotas: {total['D']}")
    print(f"Gols pró: {total['gp']} | Gols contra: {total['gc']}")
    print(f"Saldo: {total['gp']-total['gc']}")

    print("\n🏠 DESEMPENHO EM CASA")
    print(f"Vitórias: {casa['V']} | Empates: {casa['E']} | Derrotas: {casa['D']}")

    print("\n✈️ DESEMPENHO FORA")
    print(f"Vitórias: {fora['V']} | Empates: {fora['E']} | Derrotas: {fora['D']}")

    print(f"\n⭐ Aproveitamento: {aproveitamento:.1f}%")

    pausar()


def listar_jogos(jogos):
    print("\n===== LISTA DE JOGOS =====")
    for j in jogos:
        r = classificar(j)
        print(f"{j['data']} | {j['local']} | vs {j['adv']} | {j['pro']}x{j['contra']} | {r}")

    pausar()


def mostrar_sequencias(jogos):
    print("\n===== SEQUÊNCIAS =====")
    print("Maior sequência de vitórias:", maior_sequencia(jogos, "V"))
    print("Maior sequência de empates:", maior_sequencia(jogos, "E"))
    print("Maior sequência de derrotas:", maior_sequencia(jogos, "D"))

    pausar()


def main():
    try:
        jogos = ler_jogos(ARQUIVO)
    except FileNotFoundError:
        print("❌ Arquivo jogos.csv não encontrado na pasta!")
        print("Coloque o arquivo na mesma pasta do main.py")
        return

    while True:
        print("\n==============================")
        print(" ANALISADOR DE TEMPORADA ")
        print("==============================")
        print("1 - Ver resumo")
        print("2 - Listar jogos")
        print("3 - Ver sequências")
        print("4 - Ver gráfico de pontos")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            mostrar_resumo(jogos)

        elif op == "2":
            listar_jogos(jogos)

        elif op == "3":
            mostrar_sequencias(jogos)

        elif op == "4":
            grafico_pontos(jogos)

        elif op == "0":
            print("Encerrando...")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()