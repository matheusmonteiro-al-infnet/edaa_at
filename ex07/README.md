
Lista de adjacência (não direcionado, não ponderado)
| vértice   | vizinhos     |
|-----------|--------------|
| Idris     | Kamil, Talia |
| Kamil     | Idris, Lina  |
| Talia     | Idris, Ken   |
| Lina      | Kamil, Sasha |
| Sasha     | Lina, Marco  |
| Marco     | Ken, Sasha   |
| Ken       | Marco, Talia |

```mermaid
graph LR
Idris --- Kamil
Idris --- Talia
Kamil --- Lina
Talia --- Ken
Lina --- Sasha
Sasha --- Marco
Marco --- Ken
```

Menor caminho por BFS
| origem   | destino   | caminho                         |   arestas |
|----------|-----------|---------------------------------|-----------|
| Idris    | Sasha     | Idris -> Kamil -> Lina -> Sasha |         3 |
| Idris    | Marco     | Idris -> Talia -> Ken -> Marco  |         3 |
| Talia    | Lina      | Talia -> Idris -> Kamil -> Lina |         3 |
| Ken      | Ken       | Ken                             |         0 |


Sem caminho devolve (None, None)
| teste               | entrada                           | esperado     | obtido       | ok   |
|---------------------|-----------------------------------|--------------|--------------|------|
| vértice isolado     | shortest_path(g, 'Idris', 'Zara') | (None, None) | (None, None) | ok   |
| vértice inexistente | shortest_path(g, 'Idris', 'Xis')  | (None, None) | (None, None) | ok   |



Heurística do obrigatório mais próximo (de Idris)
| obrigatórios        | ordem escolhida     | caminho                                                  |   arestas |
|---------------------|---------------------|----------------------------------------------------------|-----------|
| Kamil, Sasha        | Kamil, Sasha        | Idris -> Kamil -> Lina -> Sasha                          |         3 |
| Kamil, Sasha, Talia | Kamil, Sasha, Talia | Idris -> Kamil -> Lina -> Sasha -> Marco -> Ken -> Talia |         6 |


Contraexemplo: outra ordem é melhor
| ordem                   |   arestas |
|-------------------------|-----------|
| Talia -> Kamil -> Sasha |         5 |
| Kamil -> Sasha -> Talia |         6 |


Ordens possíveis x BFS da heurística
|   obrigatórios (r) |   ordens (r!) |   BFS da heurística |
|--------------------|---------------|---------------------|
|                  2 |             2 |                   3 |
|                  4 |            24 |                  10 |
|                  6 |           720 |                  21 |
|                  8 |         40320 |                  36 |
|                 10 |       3628800 |                  55 |
|                 15 | 1307674368000 |                 120 |
