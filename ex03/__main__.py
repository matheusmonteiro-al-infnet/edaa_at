import random
from utils import BinaryHeap, IndexedHeap, print_table, print_tests

cases = []
heap = BinaryHeap.build_heap([])
cases.append(("vazia: contains", "contains(5)", False, heap.contains(5)))
cases.append(("vazia: delete", "delete(5)", False, heap.delete(5)))
heap = BinaryHeap.build_heap([50, 30, 40, 10, 20])
cases.append(("inexistente", "delete(99)", False, heap.delete(99)))
cases.append(("heap intacta", "data", [50, 30, 40, 10, 20], heap.data))
heap = BinaryHeap.build_heap([7])
cases.append(("elemento", "delete(7)", True, heap.delete(7)))
cases.append(("ficou vazia", "len()", 0, len(heap)))
print_tests("Casos explícitos", cases)

rows = []
heap = BinaryHeap.build_heap([90, 80, 70, 40, 50, 60, 65, 10, 20])
rows.append(["(inicial)", str(heap.data), BinaryHeap.is_valid_heap(heap.data), 0, 0])
for value in (80, 90, 10, 65):
    heap.reset_counter()
    heap.delete(value)
    rows.append([
        f"delete({value})",
        str(heap.data),
        BinaryHeap.is_valid_heap(heap.data),
        heap.comparisons,
        heap.swaps
    ])
print_table(
    title="A heap continua válida após cada delete",
    rows=rows,
    headers=["operação", "lista interna", "válida?", "comparações", "trocas"]
)

heap = BinaryHeap.build_heap([100, 20, 99, 10, 15, 90, 95, 5, 8, 12, 13, 85, 89])
before = heap.data
heap.reset_counter()
heap.delete(10)
print_table(
    title="Substituto que precisa subir",
    rows=[
        ["antes", str(before), BinaryHeap.is_valid_heap(before)],
        ["delete(10)", str(heap.data), BinaryHeap.is_valid_heap(heap.data)]
    ],
    headers=["momento", "lista interna", "válida?"]
)

heap = BinaryHeap.build_heap([5, 4, 4, 3])
before = heap.data
heap.delete(4)
print_tests(
    title="Duplicatas: remove a de menor índice",
    cases=[
        ("posições do 4 antes", str(before), [1, 2], [i for i, v in enumerate(before) if v == 4]),
        ("saiu o do índice 1", "delete(4)", [5, 3, 4], heap.data),
        ("sobrou exatamente um 4", "count(4)", 1, heap.data.count(4)),
        ("heap válida", str(heap.data), True, BinaryHeap.is_valid_heap(heap.data))
    ]
)

random.seed(7)
DELETIONS = 100
rows = []
for n in (1000, 2000, 4000, 8000):
    values = random.sample(range(n * 10), n)
    targets = random.sample(values, DELETIONS)
    plain = BinaryHeap.build_heap(values)
    indexed = IndexedHeap(values)
    plain.reset_counter()
    indexed.reset_counter()
    for target in targets:
        assert plain.delete(target)
        assert indexed.delete(target)
    assert sorted(plain.data) == sorted(indexed.data)
    assert BinaryHeap.is_valid_heap(plain.data) and BinaryHeap.is_valid_heap(indexed.data)
    rows.append([
        n,
        plain.comparisons,
        plain.comparisons / DELETIONS,
        indexed.comparisons,
        indexed.comparisons / DELETIONS,
        len(plain),
        len(indexed) * 2
    ])
print_table(
    title=f"{DELETIONS} deleções: comparações",
    rows=rows,
    headers=[
        "n",
        "BinaryHeap",
        "por delete (simples)",
        "IndexedHeap",
        "por delete (indexada)",
        "guardados (simples)",
        "guardados (indexada)"
    ]
)
