from utils import Graph, print_table, print_tests

EDGES = [
    ("A", "C"), ("A", "B"), ("B", "D"), ("C", "D"),
    ("D", "E"), ("C", "F"), ("F", "E"), ("E", "G")
]

graph = Graph(EDGES, ordered=True)
print(graph)

for title, generator in (
    ("DFS a partir de A", graph.depth_first),
    ("BFS a partir de A", graph.breadth_first)
):
    rows = []
    for position, (vertex, path) in enumerate(generator("A"), 1):
        rows.append([position, vertex, " -> ".join(path), len(path) - 1])
    print_table(
        title=title,
        rows=rows,
        headers=["ordem", "vértice", "caminho", "arestas"]
    )

depth = dict(graph.depth_first("A"))
breadth = dict(graph.breadth_first("A"))
shuffled = Graph(list(reversed(EDGES)), ordered=True)
print_tests(
    title="Visita única, menor caminho e determinismo",
    cases=[
        ("visita única (DFS)", "len == vértices", len(graph.adj), len(depth)),
        ("visita única (BFS)", "len == vértices", len(graph.adj), len(breadth)),
        ("BFS é menor ou igual", "todos os vértices", True, all(len(breadth[v]) <= len(depth[v]) for v in breadth)),
        ("determinismo", "arestas inseridas ao contrário", True, list(shuffled.depth_first("A")) == list(graph.depth_first("A"))),
        ("é gerador: entrega um por vez", "next(...)", ("A", ["A"]), next(graph.depth_first("A")))
    ]
)

unordered = Graph(EDGES)
print_table(
    title="Custo de cada operação",
    rows=[
        ["ordered=False", "inserção", "O(d)", "O(1)", "O(1)"],
        ["ordered=True", "alfabética", "O(1)", "O(d log d)", "O(1)"]
    ],
    headers=["grafo", "ordem dos vizinhos", "neighbors", "add_edge", "has_edge"]
)
print_tests(
    title="Ordem dos vizinhos e has_edge",
    cases=[
        ("ordenado", "neighbors('A')", ["B", "C"], graph.neighbors("A")),
        ("sem ordenar", "neighbors('A')", ["C", "B"], unordered.neighbors("A")),
        ("has_edge", "has_edge('A', 'B')", True, graph.has_edge("A", "B"))
    ]
)
