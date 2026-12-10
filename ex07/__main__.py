from math import factorial
from utils import Graph, print_table, print_tests, shortest_path, visit_required

EDGES = [
    ("Idris", "Kamil"), ("Idris", "Talia"), ("Kamil", "Lina"),
    ("Lina", "Sasha"), ("Sasha", "Marco"), ("Marco", "Ken"), ("Ken", "Talia")
]

graph = Graph(EDGES, ordered=True)
print_table(
    title="Lista de adjacência (não direcionado, não ponderado)",
    rows=[[v, ", ".join(graph.neighbors(v))] for v in graph.sorted_adj],
    headers=["vértice", "vizinhos"]
)
print(graph)

rows = []
for src, dst in (("Idris", "Sasha"), ("Idris", "Marco"), ("Talia", "Lina"), ("Ken", "Ken")):
    path, distance = shortest_path(graph, src, dst)
    rows.append([src, dst, " -> ".join(path), distance])
print_table(
    title="Menor caminho por BFS",
    rows=rows,
    headers=["origem", "destino", "caminho", "arestas"]
)

isolated = Graph(EDGES, ordered=True)
isolated.add_vertex("Zara")
print_tests(
    title="Sem caminho devolve (None, None)",
    cases=[
        (
            "vértice isolado", "shortest_path(g, 'Idris', 'Zara')",
            (None, None), shortest_path(isolated, "Idris", "Zara")
        ),
        (
            "vértice inexistente", "shortest_path(g, 'Idris', 'Xis')",
            (None, None), shortest_path(graph, "Idris", "Xis")
        )
    ]
)

rows = []
for required in (["Kamil", "Sasha"], ["Kamil", "Sasha", "Talia"]):
    path, distance, order = visit_required(graph, "Idris", required)
    rows.append([", ".join(required), ", ".join(order), " -> ".join(path), distance])
print_table(
    title="Heurística do obrigatório mais próximo (de Idris)",
    rows=rows,
    headers=["obrigatórios", "ordem escolhida", "caminho", "arestas"]
)

rows = []
for order in (["Talia", "Kamil", "Sasha"], ["Kamil", "Sasha", "Talia"]):
    stops = ["Idris"] + order
    total = sum(shortest_path(graph, a, b)[1] for a, b in zip(stops, stops[1:]))
    rows.append([" -> ".join(order), total])
print_table(
    title="Contraexemplo: outra ordem é melhor",
    rows=rows,
    headers=["ordem", "arestas"]
)

print_table(
    title="Ordens possíveis x BFS da heurística",
    rows=[[r, factorial(r), r * (r + 1) // 2] for r in (2, 4, 6, 8, 10, 15)],
    headers=["obrigatórios (r)", "ordens (r!)", "BFS da heurística"]
)
