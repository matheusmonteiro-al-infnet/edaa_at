import random
from utils import (
    BinaryHeap,
    print_table,
    print_tests,
    top_k_all,
    top_k_stream
)

heap = BinaryHeap()
VALUES = [5, 3, 8, 1, 9, 2, 7]
rows = []
for value in VALUES:
    heap.reset_counter()
    heap.push(value)
    rows.append([
        f"push({value})",
        str(heap.data),
        heap.peek(),
        len(heap),
        heap.comparisons,
        heap.swaps
    ])
print_table(
    title="Push: estado, comparações e swaps por operação",
    rows=rows,
    headers=[
        "operação",
        "lista interna",
        "peek()",
        "len()",
        "comparações",
        "swaps"
    ]
)
rows = []
while len(heap):
    heap.reset_counter()
    size_before = len(heap)
    root = heap.pop()
    rows.append([
        f"pop() -> {root}",
        str(heap.data),
        heap.peek(),
        size_before,
        len(heap),
        heap.comparisons,
        heap.swaps
    ])
print_table(
    title="Pop: a raiz sai e a última folha desce",
    rows=rows,
    headers=[
        "operação",
        "lista interna",
        "peek()",
        "len() antes",
        "len() depois",
        "comparações",
        "swaps"
    ]
)
heap = BinaryHeap()
for value in VALUES:
    heap.push(value)
output = []
while len(heap):
    output.append(heap.pop())
print_tests(
    title="Esvaziar a heap ordena (heapsort)",
    cases=[
        ("max-heap: decrescente", "pop() até esvaziar", sorted(VALUES, reverse=True), output),
        ("heap vazia: pop", "pop() em heap vazia", None, BinaryHeap().pop()),
        ("heap vazia: peek", "peek() em heap vazia", None, BinaryHeap().peek()),
        ("heap vazia: len", "len() em heap vazia", 0, len(BinaryHeap())),
    ]
)

random.seed(7)
stream = [random.randint(1, 100000) for _ in range(10000)]
K = 5
fixed, comp_a, swaps_a, discarded_a = top_k_stream(stream, K)
full, comp_b, swaps_b, discarded_b= top_k_all(stream, K)
expected = sorted(stream, reverse=True)[:K]
print_tests(
    title=f"Top-{K} de um fluxo de {len(stream)} números",
    cases=[
        ("(a) heap fixa de tamanho k", "top_k_stream(stream, k)", expected, fixed),
        ("(b) inserir tudo e extrair", "top_k_all(stream, k)", expected, full),
    ]
)

print_table(
    title=f"Custo das duas estratégias (n = {len(stream)}, k = {K})",
    rows=[
        ["(a) heap mínima de tamanho k", comp_a, swaps_a, discarded_a, K,"O(n log k)", "O(k)"],
        ["(b) inserir tudo e extrair k", comp_b, swaps_b, discarded_b, len(stream), "O(n + k log n)", "O(n)"],
    ],
    headers=["estratégia", "comparações", "swaps", "descartados", "elementos guardados", "tempo", "memória"]
)
