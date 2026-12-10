```mermaid
graph LR
A -->|4| B
A -->|1| C
B -->|5| D
C -->|2| B
C -->|8| D
C -->|10| E
D -->|2| E
```

Grafo ponderado
| teste                        | entrada            | esperado   | obtido   | ok   |
|------------------------------|--------------------|------------|----------|------|
| direcionado: só ida          | has_edge('B', 'A') | False      | False    | ok   |
| não direcionado: ida e volta | has_edge('B', 'A') | True       | True     | ok   |
| peso zero rejeitado          | add_edge(.., 0)    | True       | True     | ok   |
| peso negativo rejeitado      | add_edge(.., -3)   | True       | True     | ok   |
| peso quebrado rejeitado      | add_edge(.., 1.5)  | True       | True     | ok   |



dist e prev a partir de A (direcionado)
| vértice   |   dist | prev   |
|-----------|--------|--------|
| A         |      0 | -      |
| B         |      3 | C      |
| C         |      1 | A      |
| D         |      8 | B      |
| E         |     10 | D      |


shortest_path_cost
| origem   | destino   | caminho               |   custo |
|----------|-----------|-----------------------|---------|
| A        | E         | A -> C -> B -> D -> E |      10 |
| A        | B         | A -> C -> B           |       3 |
| E        | A         | sem caminho           |     inf |


Com e sem heap: grafo esparso (E = 3V)
|   V |    E |   relaxamentos |   extrações linear |   extrações heap |   seleção linear |   seleção heap |   linear ÷ heap |
|-----|------|----------------|--------------------|------------------|------------------|----------------|-----------------|
|  50 |  150 |            150 |                 50 |               61 |              579 |            416 |            1.39 |
| 100 |  300 |            300 |                100 |              123 |             2438 |           1079 |            2.26 |
| 200 |  600 |            600 |                200 |              243 |             8413 |           2559 |            3.29 |
| 400 | 1200 |           1200 |                400 |              482 |            32504 |           5993 |            5.42 |
| 800 | 2400 |           2400 |                800 |              942 |           140303 |          13710 |           10.23 |


Com e sem heap: grafo denso (E = V²/4)
|   V |      E |   relaxamentos |   extrações linear |   extrações heap |   seleção linear |   seleção heap |   linear ÷ heap |
|-----|--------|----------------|--------------------|------------------|------------------|----------------|-----------------|
|  50 |    625 |            625 |                 50 |              109 |             1077 |           1132 |            0.95 |
| 100 |   2500 |           2500 |                100 |              285 |             4607 |           3782 |            1.22 |
| 200 |  10000 |          10000 |                200 |              664 |            19321 |          10656 |            1.81 |
| 400 |  40000 |          40000 |                400 |             1526 |            78596 |          28581 |            2.75 |
| 800 | 160000 |         160000 |                800 |             3354 |           317152 |          70389 |            4.51 |

