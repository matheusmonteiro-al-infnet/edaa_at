from utils import Graph, print_table, print_tests

EDGES = [
    ("Berco_A", "Patio_1", 4), ("Berco_A", "Patio_2", 7),
    ("Berco_B", "Patio_2", 3), ("Berco_B", "Patio_3", 6),
    ("Patio_1", "Patio_2", 2), ("Patio_2", "Patio_3", 2),
    ("Patio_1", "Alfandega", 8), ("Patio_2", "Alfandega", 5),
    ("Patio_3", "Centro_Logistico", 4), ("Alfandega", "Centro_Logistico", 3)
]
SHORT = {
    "Alfandega": "Alf",
    "Berco_A": "BeA",
    "Berco_B": "BeB",
    "Centro_Logistico": "CeL",
    "Patio_1": "Pa1",
    "Patio_2": "Pa2",
    "Patio_3": "Pa3"
}

port = Graph(EDGES, ordered=True)
print(port)

dist = port.floyd_warshall()
counters = dict(port.counters)
names = sorted(port.adj)
print_table(
    title="Floyd-Warshall: matriz de distâncias",
    rows=[[i] + [dist[i][j] for j in names] for i in names],
    headers=["de \\ para"] + [SHORT[n] for n in names]
)
print_table(
    title="Custo do Floyd-Warshall",
    rows=[[len(names), len(names) ** 3, counters["checks"], counters["improvements"]]],
    headers=["V", "V³", "verificações", "melhorias"]
)

from_a, _ = port.dijkstra("Berco_A")
rows = []
for v in names:
    rows.append([
        v,
        from_a[v],
        dist["Berco_A"][v],
        "ok" if from_a[v] == dist["Berco_A"][v] else "FALHOU"
    ])
print_table(
    title="Dijkstra de Berco_A x linha da matriz",
    rows=rows,
    headers=["destino", "Dijkstra", "Floyd-Warshall", "ok"]
)
print_tests(
    title="Validação com Dijkstra",
    cases=[
        ("linha inteira igual", "dijkstra == matriz['Berco_A']", True, from_a == dist["Berco_A"])
    ]
)

rows = []
for threshold in (2, 3, 4, 5, 6, 8):
    groups = port.components(threshold)
    active = sum(1 for _, _, w in EDGES if w <= threshold)
    text = " ".join("{" + ", ".join(SHORT[v] for v in group) + "}" for group in groups)
    rows.append([threshold, active, len(groups), text])
print_table(
    title="Componentes por limite",
    rows=rows,
    headers=["limite", "arestas ativas", "componentes", "grupos"]
)

rows = []
for threshold in (4, 6):
    active = [edge for edge in EDGES if edge[2] <= threshold]
    critical = []
    for edge in active:
        rest = Graph([e for e in active if e != edge], ordered=True)
        for area in port.adj:
            rest.add_vertex(area)
        if len(rest.components()) > 1:
            critical.append(f"{SHORT[edge[0]]}-{SHORT[edge[1]]}")
    rows.append([threshold, len(active), len(critical), " ".join(critical)])
print_table(
    title="Conexões cuja falta parte a rede",
    rows=rows,
    headers=["limite", "arestas ativas", "críticas", "quais"]
)
