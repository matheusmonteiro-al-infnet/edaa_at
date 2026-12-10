import random
from utils import BinaryHeap, print_tests, print_table

cases = []
for name, items, expected in (
        ("vazio", [], True),
        ("1 elemento", [5], True),
        ("2 elementos válidos", [5, 3], True),
        ("2 elementos inválidos", [3, 5], False),
        ("válido maior", [9, 8, 7, 1, 3, 2], True),
        ("iguais", [4, 4, 4, 4], True),
        ("erro só na última folha", [9, 8, 7, 1, 3, 8], False),
        ("crescente", [1, 2, 3, 4, 5], False),
        ("decrescente", [5, 4, 3, 2, 1], True)
    ):
    cases.append((name, str(items), expected, BinaryHeap.is_valid_heap(items)))
print_tests("is_valid_heap (max-heap)", cases)

arrays = [
    [3, 9, 2, 1, 4, 5],
    [1, 2, 3, 4, 5, 6, 7],
    [7, 6, 5, 4, 3, 2, 1],
    [5], []
]
rows = []
for items in arrays:
    heap = BinaryHeap.build_heap(items)
    rows.append([
        str(items),
        str(heap.data),
        BinaryHeap.is_valid_heap(heap.data),
        heap.comparisons,
        heap.swaps
    ])
print_table(
    title="build_heap",
    rows=rows,
    headers=["entrada", "heap", "válida?", "comparações", "trocas"]
)

SIZES = [1000, 2000, 4000, 8000, 16000]
random.seed(7)
for label, make in (
    ("crescente", lambda n: list(range(n))),
    ("aleatória", lambda n: random.sample(range(n * 10), n))
    ):
    rows = []
    for n in SIZES:
        items = make(n)
        bottom_up = BinaryHeap.build_heap(items)
        one_by_one = BinaryHeap.build_by_insertion(items)
        assert BinaryHeap.is_valid_heap(bottom_up.data)
        assert BinaryHeap.is_valid_heap(one_by_one.data)
        total_build = bottom_up.comparisons + bottom_up.swaps
        total_insert = one_by_one.comparisons + one_by_one.swaps
        rows.append([
            n,
            bottom_up.comparisons, bottom_up.swaps,
            one_by_one.comparisons, one_by_one.swaps,
            bottom_up.comparisons / n, one_by_one.comparisons / n,
            total_insert / total_build
        ])
    print_table(
        title=f"Entrada {label}",
        rows=rows,
        headers=[
            "n",
            "comp build", "trocas build",
            "comp insert", "trocas insert",
            "comp build / n", "comp insert / n",
            "insert / build"
        ],
        floatfmt=(".0f",) * 5 + (".2f",) * 3
    )
