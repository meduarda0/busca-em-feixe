# A matriz abaixo representa as distâncias entre as cidades.
distancias = [
    [0, 10, 15, 20, 18],
    [10, 0, 35, 25, 17],
    [15, 35, 0, 30, 28],
    [20, 25, 30, 0, 12],
    [18, 17, 28, 12, 0]
]

cidades = ["A", "B", "C", "D", "E"]

def mostrar_caminho(caminho):
    return " -> ".join(cidades[i] for i in caminho)

def beam_search(inicio=0, beam_width=2):
    feixe = [([inicio], 0)]
    nivel = 1

    while True:
        print(f"\nNÍVEL {nivel}")
        print("Feixe atual:")

        for caminho, custo in feixe:
            print(f"{mostrar_caminho(caminho)} | custo = {custo}")

        novos = []
        terminou = True

        for caminho, custo_atual in feixe: #expande cada caminho do feixe
            if len(caminho) == len(cidades):
                novos.append((caminho, custo_atual))
                continue

            terminou = False
            cidade_atual = caminho[-1]
            print(f"\nExpandindo: {mostrar_caminho(caminho)}")

            for proxima in range(len(cidades)):
                if proxima not in caminho:
                    novo_caminho = caminho + [proxima]
                    novo_custo = custo_atual + distancias[cidade_atual][proxima]

                    print(
                        f"  -> {mostrar_caminho(novo_caminho)} | custo = {novo_custo}"
                    )

                    novos.append((novo_caminho, novo_custo))

        if terminou:
            break
        
        novos.sort(key=lambda x: x[1]) # Ordena pelo menor custo
        print("\nApós ordenar pelo menor custo:")

        for caminho, custo in novos:
            print(f"{mostrar_caminho(caminho)} | {custo}")

        feixe = novos[:beam_width] # Mantém apenas os melhores caminhos
        print(f"\nMantendo apenas os {beam_width} melhores caminhos:")

        for caminho, custo in feixe:
            print(f"{mostrar_caminho(caminho)} | {custo}")

        nivel += 1

    #fechamento do ciclo do Caixeiro Viajante. O algoritmo retorna para a cidade inicial.
    melhor_rota = None
    menor_custo = float("inf")

    for caminho, custo in feixe:
        custo_total = custo + distancias[caminho[-1]][inicio]

        if custo_total < menor_custo:
            menor_custo = custo_total
            melhor_rota = caminho + [inicio]

    return melhor_rota, menor_custo

#execução
rota, custo = beam_search(
    inicio=0,
    beam_width=2
)

print("\nRESULTADO FINAL")
print("Melhor rota encontrada:")
print(mostrar_caminho(rota))
print(f"\nDistância total: {custo}")