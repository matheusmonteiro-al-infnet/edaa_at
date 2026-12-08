from tabulate import tabulate

class BinaryHeap:
    def __init__(self, data:list=[], is_max:bool=True):
        self.__data = list(data) if data is not None else []
        self.__is_max = is_max
        self.__comparisons = 0
        self.__swaps = 0

    def reset_counter(self):
        self.__comparisons = 0
        self.__swaps = 0

    @property
    def data(self):
        return self.__data.copy()

    @property
    def comparisons(self):
        return self.__comparisons

    @property
    def swaps(self):
        return self.__swaps

    def __parent(self, i:int):
        return (i - 1) // 2

    def __left(self, i:int):
        return 2 * i + 1

    def __right(self, i:int):
        return 2 * i + 2

    def __swap(self, i:int, j:int):
        self.__data[i], self.__data[j] = self.__data[j], self.__data[i]
        self.__swaps += 1

    def __higher(self, i:int, j:int):
        self.__comparisons += 1
        if self.__is_max:
            return self.__data[i] > self.__data[j]
        return self.__data[i] < self.__data[j]

    def __sift_up(self, i:int):
        while i > 0:
            parent = self.__parent(i)
            if not self.__higher(i, parent):
                break
            self.__swap(i, parent)
            i = parent

    def __sift_down(self, i:int):
        n = len(self.__data)
        while True:
            left = self.__left(i)
            right = self.__right(i)
            best = i
            if left < n and self.__higher(left, best):
                best = left
            if right < n and self.__higher(right, best):
                best = right
            if best == i:
                break
            self.__swap(i, best)
            i = best

    def push(self, x):
        self.__data.append(x)
        self.__sift_up(len(self.__data) - 1)

    def pop(self):
        if not self.__data:
            return None
        if len(self.__data) == 1:
            return self.__data.pop()
        root = self.__data[0]
        self.__data[0] = self.__data.pop()
        self.__sift_down(0)
        return root

    def peek(self):
        if not self.__data:
            return None
        return self.__data[0]

    def exceeds_root(self, x):
        self.__comparisons += 1
        return x > self.peek()

    def contains(self, x):
        for value in self.__data:
            self.__comparisons += 1
            if value == x:
                return True
        return False

    def delete(self, x) -> bool:
        index = -1
        for i, value in enumerate(self.__data):
            self.__comparisons += 1
            if value == x:
                index = i
                break
        if index == -1:
            return False
        last = self.__data.pop()
        if index == len(self.__data):
            return True
        removed = self.__data[index]
        self.__data[index] = last
        self.__comparisons += 1
        if self.__is_max == (last > removed):
            self.__sift_up(index)
        else:
            self.__sift_down(index)
        return True

    @classmethod
    def build_heap(cls, data:list, is_max:bool=True):
        heap = cls(data, is_max)
        for i in range((len(heap) - 2) // 2, -1, -1):
            heap.__sift_down(i)
        return heap

    @classmethod
    def build_by_insertion(cls, data: list, is_max:bool=True):
        heap = cls(is_max=is_max)
        for value in data:
            heap.push(value)
        return heap

    @staticmethod
    def is_valid_heap(items:list, is_max:bool=True):
        n = len(items)
        for i in range((n - 2) // 2 + 1):
            for child in (2 * i + 1, 2 * i + 2):
                if child >= n:
                    continue
                if is_max and items[i] < items[child]:
                    return False
                if not is_max and items[i] > items[child]:
                    return False
        return True


    def __len__(self):
        return len(self.__data)

def top_k_stream(stream, k:int):
    heap = BinaryHeap(is_max=False)
    discarded = 0
    if k < 0:
        return [], 0, 0, 0
    for x in stream:
        if len(heap) < k:
            heap.push(x)
            continue
        if heap.exceeds_root(x):
            heap.pop()
            heap.push(x)
        else:
            discarded += 1
    result = sorted(heap.data, reverse=True)
    return result, heap.comparisons, heap.swaps, discarded

def top_k_all(stream, k:int):
    heap = BinaryHeap.build_heap(list(stream))
    result = [heap.pop() for _ in range(min(k, len(heap)))]
    return result, heap.comparisons, heap.swaps, 0

def print_table(title: str, rows: list, headers: list = None, floatfmt=".2f") -> None:
    if rows and isinstance(rows[0], dict):
        if headers is None:
            headers = list(rows[0])
        rows = [[row[name] for name in headers] for row in rows]
    print(f"\n{title}")
    print(tabulate(rows, headers=headers, tablefmt="github", floatfmt=floatfmt))
    print()

def print_tests(title: str, cases: list) -> None:
    rows = []
    for name, given, expected, got in cases:
        rows.append([name, given, expected, got, "ok" if expected == got else "FALHOU"])
    print_table(title, rows, ["teste", "entrada", "esperado", "obtido", "ok"])
    print()
