import random
from utils import Graph, print_table, print_tests

EDGES = [
    ("A", "B", 4), ("A", "C", 1), ("C", "B", 2), ("B", "D", 5),
    ("C", "D", 8), ("D", "E", 2), ("C", "E", 10)
]

directed = Graph(EDGES, directed=True, ordered=True)
undirected = Graph(EDGES, ordered=True)
print(directed)

def rejects(weight):
    try:
        Graph([("A", "B", weight)], ordered=True)
    except ValueError:
        return True
    return False

print_tests(
    title="Grafo ponderado",
    cases=[
        ("direcionado: só ida", "has_edge('B', 'A')", False, directed.has_edge("B", "A")),
        ("não direcionado: ida e volta", "has_edge('B', 'A')", True, undirected.has_edge("B", "A")),
        ("peso zero rejeitado", "add_edge(.., 0)", True, rejects(0)),
        ("peso negativo rejeitado", "add_edge(.., -3)", True, rejects(-3)),
        ("peso quebrado rejeitado", "add_edge(.., 1.5)", True, rejects(1.5))
    ]
)

dist, prev = directed.dijkstra("A")
print_table(
    title="dist e prev a partir de A (direcionado)",
    rows=[[v, dist[v], prev[v] or "-"] for v in sorted(directed.adj)],
    headers=["vértice", "dist", "prev"]
)

rows = []
for src, dst in (("A", "E"), ("A", "B"), ("E", "A")):
    path, cost = directed.shortest_path_cost(src, dst)
    rows.append([src, dst, " -> ".join(path) if path else "sem caminho", cost])
print_table(
    title="shortest_path_cost",
    rows=rows,
    headers=["origem", "destino", "caminho", "custo"],
    floatfmt=".0f"
)

def random_graph(v, e):
    graph = Graph(directed=True, ordered=True)
    for i in range(v):
        graph.add_edge(i, (i + 1) % v, random.randint(1, 100))
    added = v
    while added < e:
        a, b = random.randrange(v), random.randrange(v)
        if a != b and not graph.has_edge(a, b):
            graph.add_edge(a, b, random.randint(1, 100))
            added += 1
    return graph

random.seed(7)
for label, edges_of in (
    ("esparso (E = 3V)", lambda v: 3 * v),
    ("denso (E = V²/4)", lambda v: v * v // 4)
):
    rows = []
    for v in (50, 100, 200, 400, 800):
        graph = random_graph(v, edges_of(v))
        linear_dist, _ = graph.dijkstra(0, use_heap=False)
        linear = dict(graph.counters)
        heap_dist, _ = graph.dijkstra(0, use_heap=True)
        heap = dict(graph.counters)
        assert linear_dist == heap_dist
        rows.append([
            v, edges_of(v), linear["relaxations"],
            linear["extractions"], heap["extractions"],
            linear["selection"], heap["selection"],
            linear["selection"] / heap["selection"]
        ])
    print_table(
        title=f"Com e sem heap: grafo {label}",
        rows=rows,
        headers=[
            "V", "E", "relaxamentos",
            "extrações linear", "extrações heap",
            "seleção linear", "seleção heap",
            "linear ÷ heap"
        ]
    )
