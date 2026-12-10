from itertools import permutations
from utils import BinaryHeap, Graph, print_table, print_tests

EDGES = [
    ("Centro", "Botafogo", 18), ("Centro", "Tijuca", 16),
    ("Centro", "Madureira", 34), ("Botafogo", "Copacabana", 10),
    ("Botafogo", "Ipanema", 14), ("Botafogo", "Centro", 20),
    ("Copacabana", "Ipanema", 9), ("Copacabana", "Botafogo", 12),
    ("Copacabana", "Centro", 28), ("Ipanema", "Copacabana", 10),
    ("Ipanema", "Botafogo", 16), ("Ipanema", "Barra", 30),
    ("Tijuca", "Centro", 18), ("Tijuca", "Madureira", 26),
    ("Tijuca", "Botafogo", 22), ("Madureira", "Tijuca", 30),
    ("Madureira", "Centro", 35), ("Madureira", "Jacarepagua", 28),
    ("Jacarepagua", "Barra", 18), ("Jacarepagua", "Madureira", 26),
    ("Barra", "Jacarepagua", 16), ("Barra", "Ipanema", 32),
    ("Barra", "Centro", 40)
]
DELIVERIES = [
    ("Copacabana", 10, 45, 4), ("Ipanema", 25, 75, 5),
    ("Tijuca", 15, 60, 3), ("Madureira", 60, 130, 3),
    ("Jacarepagua", 80, 150, 2), ("Botafogo", 20, 70, 2)
]
HUBS = ["Barra", "Centro"]

graph = Graph(EDGES, directed=True, ordered=True)
print(graph)

def clock(t):
    return f"{9 + t // 60:02d}:{t % 60:02d}"

def precompute(g, points):
    table = {}
    relaxations = 0
    for point in sorted(points):
        table[point] = g.dijkstra(point)
        relaxations += g.counters["relaxations"]
    return table, relaxations

def travel_cost(table, u, v):
    dist, prev = table.get(u, ({}, {}))
    if dist.get(v, float("inf")) == float("inf"):
        return float("inf"), None
    return dist[v], Graph.build_path(prev, v)

def evaluate(table, at, t, delivery):
    place, opening, closing, _ = delivery
    cost, _ = travel_cost(table, at, place)
    if cost == float("inf"):
        return None
    arrival = t + cost
    waiting = max(0, opening - arrival)
    return cost, waiting, arrival + waiting, max(0, arrival - closing)

def score(evaluation, delivery):
    cost, waiting, _, delay = evaluation
    place, _, closing, priority = delivery
    return (int(delay > 0), (cost + waiting) / priority, closing, place)

def plan(table, start, deliveries):
    at, t = start, 0
    pending = {d[0]: d for d in deliveries}
    route = [start]
    log, late = [], []
    while pending:
        heap = BinaryHeap(is_max=False)
        for place in pending:
            evaluation = evaluate(table, at, t, pending[place])
            if evaluation is not None:
                heap.push(score(evaluation, pending[place]))
        if not len(heap):
            break
        flag, ratio, closing, place = heap.pop()
        delivery = pending.pop(place)
        cost, waiting, after, delay = evaluate(table, at, t, delivery)
        route += travel_cost(table, at, place)[1][1:]
        log.append([
            len(log) + 1, place, delivery[3], t, cost, waiting, after,
            clock(after), f"{delivery[1]}-{closing}",
            f"ATRASO {delay}" if delay else "no prazo",
            f"({flag}, {ratio:.1f}, {closing})"
        ])
        if delay:
            late.append((place, after - waiting, delay))
        at, t = place, after
    options = []
    for hub in HUBS:
        cost, path = travel_cost(table, at, hub)
        if path is not None:
            options.append((cost, hub, path))
    back = min(options) if options else None
    if back:
        route += back[2][1:]
        t += back[0]
    return {
        "route": route,
        "total": t,
        "late": late,
        "log": log,
        "back": back[1] if back else None,
        "undelivered": sorted(pending)
    }

def exact(table, start, deliveries):
    best = None
    for order in permutations(deliveries):
        at, t, late, minutes = start, 0, 0, 0
        for delivery in order:
            _, _, t, delay = evaluate(table, at, t, delivery)
            at = delivery[0]
            late += delay > 0
            minutes += delay
        t += min(travel_cost(table, at, hub)[0] for hub in HUBS)
        candidate = (t, late, minutes, [d[0] for d in order])
        if best is None or candidate < best:
            best = candidate
    return best

rows = []
for place in ("Centro", "Madureira"):
    for neighbor in graph.neighbors(place):
        rows.append([place, neighbor, graph.adj[place][neighbor]])
print_table(
    title="Consultas de adjacência",
    rows=rows,
    headers=["de", "para", "minutos"]
)

table, relaxations = precompute(graph, graph.adj)

print_table(
    title="Minutos do hub até cada entrega",
    rows=[[hub] + [travel_cost(table, hub, d[0])[0] for d in DELIVERIES] for hub in HUBS],
    headers=["hub"] + [d[0] for d in DELIVERIES]
)
plans = {hub: plan(table, hub, DELIVERIES) for hub in HUBS}
rows = []
for hub in HUBS:
    rows.append([
        hub,
        plans[hub]["total"],
        len(plans[hub]["late"]),
        sum(d for _, _, d in plans[hub]["late"])
    ])
print_table(
    title="Rota da heurística a partir de cada hub",
    rows=rows,
    headers=["hub", "tempo total", "entregas atrasadas", "minutos de atraso"]
)
START = min(HUBS, key=lambda h: (plans[h]["total"], len(plans[h]["late"]), h))
result = plans[START]
print_table(
    title="Hub escolhido",
    rows=[[START]],
    headers=["hub inicial"]
)

matrix = graph.floyd_warshall()
assert all(table[u][0] == matrix[u] for u in graph.adj)
queries = len(DELIVERIES) * (len(DELIVERIES) + 1) // 2
print_table(
    title="Dijkstra de cada ponto x Floyd-Warshall",
    rows=[
        ["8 x Dijkstra", f"{relaxations} relaxamentos"],
        ["Floyd-Warshall", f"{graph.counters['checks']} verificações"],
        ["avaliações de score, até", f"{queries} por rota"]
    ],
    headers=["abordagem", "trabalho"]
)

cost, path = travel_cost(table, "Centro", "Barra")
one_way = Graph([("Centro", "Tijuca", 16)], directed=True, ordered=True)
no_way, _ = precompute(one_way, one_way.adj)
print_tests(
    title="travel_cost",
    cases=[
        ("custo", "travel_cost('Centro', 'Barra')", 62, cost),
        ("caminho", "mesmo par", "Centro -> Botafogo -> Ipanema -> Barra", " -> ".join(path)),
        ("sem caminho (mão única)", "travel_cost('Tijuca', 'Centro')", (float("inf"), None), travel_cost(no_way, "Tijuca", "Centro")),
        ("bairro inexistente", "travel_cost('Centro', 'Lapa')", (float("inf"), None), travel_cost(table, "Centro", "Lapa"))
    ]
)

print_table(
    title=f"Log de execução (saída de {START}, 09:00)",
    rows=result["log"],
    headers=[
        "decisão", "entrega", "prioridade", "t antes", "custo", "espera",
        "t depois", "hora", "janela", "status",
        "score (atrasa, min/prio, fim)"
    ]
)

print_table(
    title="Rota e tempo total",
    rows=[
        ["rota", " -> ".join(result["route"])],
        ["retorno ao hub", result["back"]],
        ["tempo total (min)", result["total"]],
        ["chegada", clock(result["total"])]
    ],
    headers=["item", "valor"]
)
print_table(
    title="Entregas fora da janela",
    rows=[[p, clock(t), d] for p, t, d in result["late"]],
    headers=["bairro", "chegada", "atraso (min)"]
)

cut = Graph([e for e in EDGES if e[1] != "Tijuca"], directed=True, ordered=True)
cut.add_vertex("Tijuca")
cut_table, _ = precompute(cut, cut.adj)
partial = plan(cut_table, START, DELIVERIES)
print_tests(
    title="Bairro sem acesso não quebra o algoritmo",
    cases=[
        ("fica registrada", "sem vias para Tijuca", ["Tijuca"], partial["undelivered"]),
        ("as outras saem", "entregas feitas", 5, len(partial["log"]))
    ]
)

total, late, minutes, order = exact(table, START, DELIVERIES)
print_table(
    title=f"Heurística x ótimo (saindo de {START})",
    rows=[
        [
            "heurística gulosa", result["total"], len(result["late"]),
            sum(d for _, _, d in result["late"]),
            " ".join(row[1] for row in result["log"])
        ],
        ["força bruta (720 ordens)", total, late, minutes, " ".join(order)]
    ],
    headers=["método", "tempo total", "atrasadas", "min de atraso", "ordem"]
)

flipped = Graph(list(reversed(EDGES)), directed=True, ordered=True)
flipped_table, _ = precompute(flipped, flipped.adj)
again = plan(flipped_table, START, list(reversed(DELIVERIES)))
print_tests(
    title="Determinismo",
    cases=[
        ("mesma rota", "arestas e entregas invertidas", True, result["route"] == again["route"]),
        ("mesmo log", "linha por linha", True, result["log"] == again["log"])
    ]
)
