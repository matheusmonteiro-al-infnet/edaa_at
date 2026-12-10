from collections import deque
from tabulate import tabulate

class BinaryHeap:
    def __init__(self, data:list=[], is_max:bool=True):
        self._data = list(data) if data is not None else []
        self._is_max = is_max
        self._comparisons = 0
        self._swaps = 0

    def reset_counter(self):
        self._comparisons = 0
        self._swaps = 0

    @property
    def data(self):
        return self._data.copy()

    @property
    def comparisons(self):
        return self._comparisons

    @property
    def swaps(self):
        return self._swaps

    def __parent(self, i:int):
        return (i - 1) // 2

    def __left(self, i:int):
        return 2 * i + 1

    def __right(self, i:int):
        return 2 * i + 2
    
    def __higher(self, i:int, j:int):
        self._comparisons += 1
        if self._is_max:
            return self._data[i] > self._data[j]
        return self._data[i] < self._data[j]

    def _swap(self, i:int, j:int):
        self._data[i], self._data[j] = self._data[j], self._data[i]
        self._swaps += 1

    def _sift_up(self, i:int):
        while i > 0:
            parent = self.__parent(i)
            if not self.__higher(i, parent):
                break
            self._swap(i, parent)
            i = parent

    def _sift_down(self, i:int):
        n = len(self._data)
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
            self._swap(i, best)
            i = best

    def _heapify(self):
        for i in range((len(self._data) - 2) // 2, -1, -1):
            self._sift_down(i)

    def push(self, x):
        self._data.append(x)
        self._sift_up(len(self._data) - 1)

    def pop(self):
        if not self._data:
            return None
        if len(self._data) == 1:
            return self._data.pop()
        root = self._data[0]
        self._data[0] = self._data.pop()
        self._sift_down(0)
        return root

    def peek(self):
        if not self._data:
            return None
        return self._data[0]

    def exceeds_root(self, x):
        self._comparisons += 1
        return x > self.peek()

    def contains(self, x):
        for value in self._data:
            self._comparisons += 1
            if value == x:
                return True
        return False

    def delete(self, x) -> bool:
        index = -1
        for i, value in enumerate(self._data):
            self._comparisons += 1
            if value == x:
                index = i
                break
        if index == -1:
            return False
        last = self._data.pop()
        if index == len(self._data):
            return True
        removed = self._data[index]
        self._data[index] = last
        self._comparisons += 1
        if self._is_max == (last > removed):
            self._sift_up(index)
        else:
            self._sift_down(index)
        return True

    @classmethod
    def build_heap(cls, data:list, is_max:bool=True):
        heap = cls(data, is_max)
        heap._heapify()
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
        return len(self._data)

class IndexedHeap(BinaryHeap):
    def __init__(self, data:list=[], is_max:bool=True):
        super().__init__(data=data, is_max=is_max)
        self.__indexes = {}
        for i, value in enumerate(self._data):
            self._add_index(value, i)
        self._heapify()

    @property
    def indexes(self):
        return self.__indexes

    def _add_index(self, value, i:int):
        self.__indexes.setdefault(value, set()).add(i)

    def _remove_index(self, value, i:int):
        self.__indexes[value].discard(i)
        if not self.__indexes[value]:
            del self.__indexes[value]

    def _remove_at(self, index:int):
        removed = self._data[index]
        self._remove_index(removed, index)
        last_position = len(self._data) - 1
        last = self._data.pop()
        if index == last_position:
            return
        self._remove_index(last, last_position)
        self._data[index] = last
        self._add_index(last, index)
        self._comparisons += 1
        if self._is_max == (last > removed):
            self._sift_up(index)
        else:
            self._sift_down(index)

    def _swap(self, i:int, j:int):
        a, b = self._data[i], self._data[j]
        self._remove_index(a, i)
        self._remove_index(b, j)
        super()._swap(i, j)
        self._add_index(a, j)
        self._add_index(b, i)

    def push(self, x):
        self._add_index(x, len(self._data))
        super().push(x)

    def pop(self):
        if not self._data:
            return None
        root = self._data[0]
        self._remove_at(0)
        return root

    def contains(self, x):
        return x in self.__indexes

    def delete(self, x):
        if x not in self.__indexes:
            return False
        self._remove_at(min(self.indexes[x]))
        return True

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.frequency = 0
        self.top = []

class Trie:
    def __init__(self, words:list=None, top_limit:int=5):
        self.__root = TrieNode()
        self.__top_limit = top_limit
        self.visited = 0
        self.report = {}
        for word in words or []:
            self.insert(word)

    def insert(self, word:str, frequency:int=1):
        if not word:
            return
        node = self.__root
        path = [node]
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            path.append(node)
        node.is_end = True
        node.frequency += frequency
        entry = (-node.frequency, len(word), word)
        for step in path:
            self.__update_top(step, entry)

    def __update_top(self, node:TrieNode, entry:tuple):
        word = entry[2]
        node.top = [item for item in node.top if item[2] != word]
        node.top.append(entry)
        node.top.sort()
        del node.top[self.__top_limit:]

    def __find_node(self, prefix:str):
        node = self.__root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def contains(self, word:str):
        node = self.__find_node(word)
        return node is not None and node.is_end

    def starts_with(self, prefix:str):
        return self.__find_node(prefix) is not None

    def __collect(self, node:TrieNode, prefix:str, words:list, limit:int):
        self.visited += 1
        if node.is_end:
            if limit is not None and len(words) == limit:
                return True
            words.append(prefix)
        for char, child in sorted(node.children.items()):
            if self.__collect(child, prefix + char, words, limit):
                return True
        return False

    def list_words(self, limit:int=None):
        self.visited = 0
        words = []
        pruned = self.__collect(self.__root, "", words, limit)
        return words, pruned

    def autocomplete(self, prefix:str, k:int):
        self.visited = 0
        node = self.__find_node(prefix)
        if node is None or k <= 0:
            return []
        words = []
        self.__collect(node, prefix, words, k)
        return words

    def autocomplete_by_frequency(self, prefix:str, k:int):
        self.visited = 0
        node = self.__find_node(prefix)
        if node is None or k <= 0:
            return []
        if k <= self.__top_limit:
            return [word for _, _, word in node.top[:k]]
        words = []
        self.__collect(node, prefix, words, None)
        words.sort(key=lambda w: (-self.__find_node(w).frequency, len(w), w))
        return words[:k]

    def longest_prefix(self, word: str):
        node = self.__root
        prefix = ""
        for char in word:
            if char not in node.children:
                break
            node = node.children[char]
            prefix += char
        return prefix

    def __one_substitution(self, node, query:str, prefix:str, errors:int, found:list, limit:int):
        self.visited += 1
        position = len(prefix)
        if position == len(query):
            if node.is_end:
                if len(found) == limit:
                    return True
                found.append(prefix)
            return False
        expected = query[position]
        for char in sorted(node.children, key=lambda c: (c != expected, c)):
            total = errors + (char != expected)
            if total > 1:
                continue
            if self.__one_substitution(
                node.children[char],
                query,
                prefix + char,
                total,
                found,
                limit):
                return True
        return False

    def __levenshtein(self, a:str, b:str):
        previous = list(range(len(b) + 1))
        for i, char_a in enumerate(a, 1):
            current = [i]
            for j, char_b in enumerate(b, 1):
                current.append(min(
                    current[-1] + 1,
                    previous[j] + 1,
                    previous[j - 1] + (char_a != char_b)
                ))
            previous = current
        return previous[-1]

    def __answer(self, word:str, method:str, candidates:list, pruned: bool):
        self.report = {
            "method": method,
            "candidates": candidates,
            "pruned": pruned,
            "visited": self.visited
        }
        return word

    def autocorrect(self, query:str, max_candidates:int=5) -> str:
        if self.contains(query):
            self.visited = len(query)
            return self.__answer(query, "existe", [query], False)
        self.visited = 0
        candidates = []
        pruned = self.__one_substitution(self.__root, query, "", 0, candidates, max_candidates)
        if candidates:
            return self.__answer(candidates[0], "1 substituição", candidates, pruned)
        prefix = self.longest_prefix(query)
        pruned = self.__collect(self.__find_node(prefix), prefix, candidates, max_candidates)
        best = ""
        if candidates:
            best = min(candidates, key=lambda w: (self.__levenshtein(query, w), w))
        return self.__answer(best, f"prefixo '{prefix}'", candidates, pruned)

class Graph:
    def __init__(self, edges:list=None, directed:bool=False, ordered:bool=False):
        self.__directed = directed
        self.__ordered = ordered
        self.__adj = {}
        self.__sorted_adj = {}
        self.__counters = {}
        self.report = {}
        for edge in edges or []:
            self.add_edge(*edge)

    @property
    def adj(self):
        return self.__adj

    @property
    def sorted_adj(self):
        return self.__sorted_adj

    @property
    def counters(self):
        return self.__counters

    @property
    def directed(self):
        return self.__directed

    @property
    def ordered(self):
        return self.__ordered

    def add_vertex(self, v):
        if v not in self.__adj:
            self.__adj[v] = {}
            self.__sorted_adj[v] = []

    def add_edge(self, u, v, w: int = 1):
        if not isinstance(w, int) or w <= 0:
            raise ValueError(f"peso deve ser inteiro positivo: {w}")
        self.add_vertex(u)
        self.add_vertex(v)
        if u == v and not self.__directed:
            return
        new = v not in self.__adj[u]
        self.__adj[u][v] = w
        if not self.__directed:
            self.__adj[v][u] = w
        if self.__ordered and new:
            self.__sorted_adj[u].append(v)
            self.__sorted_adj[u].sort()
            if not self.__directed:
                self.__sorted_adj[v].append(u)
                self.__sorted_adj[v].sort()

    def neighbors(self, v):
        if self.__ordered:
            return self.__sorted_adj[v]
        return list(self.__adj[v])

    def has_edge(self, u, v):
        return u in self.__adj and v in self.__adj[u]

    @staticmethod
    def build_path(prev: dict, end):
        path = []
        vertex = end
        while vertex is not None:
            path.append(vertex)
            vertex = prev[vertex]
        path.reverse()
        return path

    def breadth_first(self, start):
        prev = {start: None}
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            yield vertex, self.build_path(prev, vertex)
            for neighbor in self.neighbors(vertex):
                if neighbor not in prev:
                    prev[neighbor] = vertex
                    queue.append(neighbor)

    def depth_first(self, start, visited: set = None, path: list = None):
        if visited is None:
            visited, path = set(), []
        visited.add(start)
        path = path + [start]
        yield start, path
        for neighbor in self.neighbors(start):
            if neighbor not in visited:
                yield from self.depth_first(neighbor, visited, path)

    def __relax(self, vertex, dist, prev):
        improved = []
        for neighbor in self.neighbors(vertex):
            self.__counters["relaxations"] += 1
            distance = dist[vertex] + self.__adj[vertex][neighbor]
            if distance < dist[neighbor]:
                dist[neighbor] = distance
                prev[neighbor] = vertex
                improved.append(neighbor)
        return improved

    def dijkstra(self, src, use_heap: bool = True):
        dist = {v: float("inf") for v in self.__adj}
        prev = {v: None for v in self.__adj}
        self.__counters = {"extractions": 0, "relaxations": 0, "selection": 0}
        if src not in self.__adj:
            return dist, prev
        dist[src] = 0
        if use_heap:
            heap = BinaryHeap(is_max=False)
            heap.push((0, src))
            while len(heap):
                distance, vertex = heap.pop()
                self.__counters["extractions"] += 1
                if distance > dist[vertex]:
                    continue
                for neighbor in self.__relax(vertex, dist, prev):
                    heap.push((dist[neighbor], neighbor))
            self.__counters["selection"] = heap.comparisons
        else:
            pending = {src}
            while pending:
                self.__counters["selection"] += len(pending)
                vertex = min(pending, key=lambda v: (dist[v], v))
                pending.remove(vertex)
                self.__counters["extractions"] += 1
                pending.update(self.__relax(vertex, dist, prev))
        return dist, prev

    def shortest_path_cost(self, src, dst, use_heap: bool = True):
        dist, prev = self.dijkstra(src, use_heap)
        if dist.get(dst, float("inf")) == float("inf"):
            return None, float("inf")
        return self.build_path(prev, dst), dist[dst]

    def floyd_warshall(self):
        names = sorted(self.__adj)
        dist = {i: {j: float("inf") for j in names} for i in names}
        for i in names:
            dist[i][i] = 0
            for j, w in self.__adj[i].items():
                dist[i][j] = w
        self.__counters = {"checks": 0, "improvements": 0}
        for k in names:
            for i in names:
                for j in names:
                    self.__counters["checks"] += 1
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        self.__counters["improvements"] += 1
        return dist

    def components(self, threshold: int = None):
        visited = set()
        result = []
        for start in sorted(self.__adj):
            if start in visited:
                continue
            component = []
            stack = [start]
            visited.add(start)
            while stack:
                vertex = stack.pop()
                component.append(vertex)
                for neighbor, w in self.__adj[vertex].items():
                    if neighbor in visited:
                        continue
                    if threshold is None or w <= threshold:
                        visited.add(neighbor)
                        stack.append(neighbor)
            result.append(sorted(component))
        return result

    def prim(self, start):
        visited = {start}
        heap = BinaryHeap(is_max=False)
        for neighbor, w in self.__adj[start].items():
            heap.push((w, start, neighbor))
        edges = []
        total = 0
        while len(heap):
            w, u, v = heap.pop()
            if v not in visited:
                visited.add(v)
                edges.append((u, v, w))
                total += w
                for neighbor, weight in self.__adj[v].items():
                    if neighbor not in visited:
                        heap.push((weight, v, neighbor))
        unreachable = sorted(set(self.__adj) - visited)
        self.report = {"connected": not unreachable, "unreachable": unreachable}
        return edges, total

    def __str__(self):
        arrow = "-->" if self.__directed else "---"
        weighted = any(w != 1 for edges in self.__adj.values() for w in edges.values())
        lines = ["```mermaid", "graph LR"]
        done = set()
        for u, neighbors in self.__adj.items():
            for v, w in neighbors.items():
                if self.__directed or v not in done:
                    label = f"|{w}|" if weighted else ""
                    lines.append(f"{u} {arrow}{label} {v}")
            done.add(u)
        lines.append("```")
        return "\n".join(lines)

def shortest_path(graph: Graph, src, dst):
    if src not in graph.adj or dst not in graph.adj:
        return None, None
    for vertex, path in graph.breadth_first(src):
        if vertex == dst:
            return path, len(path) - 1
    return None, None

def visit_required(graph: Graph, src, required, dst=None):
    path = [src]
    order = []
    pending = set(required) - {src}
    while pending:
        options = []
        for target in sorted(pending):
            route, distance = shortest_path(graph, path[-1], target)
            if route is not None:
                options.append((distance, target, route))
        if not options:
            return None, None, order
        _, target, route = min(options)
        path += route[1:]
        order.append(target)
        pending -= set(route)
    if dst is not None:
        route, _ = shortest_path(graph, path[-1], dst)
        if route is None:
            return None, None, order
        path += route[1:]
    return path, len(path) - 1, order

def top_k_stream(stream, k:int):
    heap = BinaryHeap(is_max=False)
    discarded = 0
    if k <= 0:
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
