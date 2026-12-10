```mermaid
graph LR
A --- C
A --- B
C --- D
C --- F
B --- D
D --- E
E --- F
E --- G
```

DFS a partir de A
|   ordem | vértice   | caminho                         |   arestas |
|---------|-----------|---------------------------------|-----------|
|       1 | A         | A                               |         0 |
|       2 | B         | A -> B                          |         1 |
|       3 | D         | A -> B -> D                     |         2 |
|       4 | C         | A -> B -> D -> C                |         3 |
|       5 | F         | A -> B -> D -> C -> F           |         4 |
|       6 | E         | A -> B -> D -> C -> F -> E      |         5 |
|       7 | G         | A -> B -> D -> C -> F -> E -> G |         6 |


BFS a partir de A
|   ordem | vértice   | caminho               |   arestas |
|---------|-----------|-----------------------|-----------|
|       1 | A         | A                     |         0 |
|       2 | B         | A -> B                |         1 |
|       3 | C         | A -> C                |         1 |
|       4 | D         | A -> B -> D           |         2 |
|       5 | F         | A -> C -> F           |         2 |
|       6 | E         | A -> B -> D -> E      |         3 |
|       7 | G         | A -> B -> D -> E -> G |         4 |


Visita única, menor caminho e determinismo
| teste                         | entrada                        | esperado     | obtido       | ok   |
|-------------------------------|--------------------------------|--------------|--------------|------|
| visita única (DFS)            | len == vértices                | 7            | 7            | ok   |
| visita única (BFS)            | len == vértices                | 7            | 7            | ok   |
| BFS é menor ou igual          | todos os vértices              | True         | True         | ok   |
| determinismo                  | arestas inseridas ao contrário | True         | True         | ok   |
| é gerador: entrega um por vez | next(...)                      | ('A', ['A']) | ('A', ['A']) | ok   |



Custo de cada operação
| grafo         | ordem dos vizinhos   | neighbors   | add_edge   | has_edge   |
|---------------|----------------------|-------------|------------|------------|
| ordered=False | inserção             | O(d)        | O(1)       | O(1)       |
| ordered=True  | alfabética           | O(1)        | O(d log d) | O(1)       |


Ordem dos vizinhos e has_edge
| teste       | entrada            | esperado   | obtido     | ok   |
|-------------|--------------------|------------|------------|------|
| ordenado    | neighbors('A')     | ['B', 'C'] | ['B', 'C'] | ok   |
| sem ordenar | neighbors('A')     | ['C', 'B'] | ['C', 'B'] | ok   |
| has_edge    | has_edge('A', 'B') | True       | True       | ok   |


