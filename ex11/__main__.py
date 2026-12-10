from utils import Graph, print_table, print_tests

EDGES = [
    ("A", "B", 4), ("A", "C", 4), ("B", "C", 2), ("B", "D", 5),
    ("C", "D", 5), ("C", "E", 7), ("D", "E", 2), ("D", "F", 6),
    ("E", "F", 2), ("E", "G", 4), ("F", "H", 4), ("G", "H", 3),
    ("G", "I", 5), ("H", "I", 5)
]
graph = Graph(EDGES, ordered=True)
print(graph)

edges, total = graph.prim("A")
rows = []
partial = 0
tree_vertices = ["A"]
for step, (u, v, w) in enumerate(edges, 1):
    partial += w
    tree_vertices.append(v)
    rows.append([step, f"{u} - {v}", w, partial, " ".join(tree_vertices)])
print_table(
    title="Prim a partir de A",
    rows=rows,
    headers=["passo", "aresta escolhida", "peso", "custo acumulado", "vértices na árvore"]
)

tree = Graph(edges, ordered=True)
print(tree)
print_tests(
    title="É árvore geradora",
    cases=[
        ("alcança todos", "componentes da árvore", 1, len(tree.components())),
        ("todos os vértices", "nº de vértices", len(graph.adj), len(tree.adj)),
        ("sem ciclo: E = V - 1", "nº de arestas", len(graph.adj) - 1, len(edges)),
        ("custo total", "soma das arestas", total, sum(w for _, _, w in edges))
    ]
)

broken = Graph(EDGES + [("X", "Y", 1), ("Y", "Z", 2)], ordered=True)
rows = []
for start in ("A", "X"):
    found, cost = broken.prim(start)
    rows.append([
        start,
        len(found),
        cost,
        broken.report["connected"],
        " ".join(broken.report["unreachable"])
    ])
print_table(
    title="Grafo não conexo",
    rows=rows,
    headers=["start", "arestas na MST", "custo", "grafo conexo?", "inalcançáveis"]
)

reversed_graph = Graph([(v, u, w) for u, v, w in reversed(EDGES)], ordered=True)
print_tests(
    title="Determinismo",
    cases=[
        ("mesmas arestas", "arestas invertidas", True, reversed_graph.prim("A") == (edges, total)),
        ("mesmo custo saindo de outro vértice", "prim('I')", total, graph.prim("I")[1])
    ]
)
