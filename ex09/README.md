```mermaid
graph LR
Berco_A ---|4| Patio_1
Berco_A ---|7| Patio_2
Patio_1 ---|2| Patio_2
Patio_1 ---|8| Alfandega
Patio_2 ---|3| Berco_B
Patio_2 ---|2| Patio_3
Patio_2 ---|5| Alfandega
Berco_B ---|6| Patio_3
Patio_3 ---|4| Centro_Logistico
Alfandega ---|3| Centro_Logistico
```

Floyd-Warshall: matriz de distâncias
| de \ para        |   Alf |   BeA |   BeB |   CeL |   Pa1 |   Pa2 |   Pa3 |
|------------------|-------|-------|-------|-------|-------|-------|-------|
| Alfandega        |     0 |    11 |     8 |     3 |     7 |     5 |     7 |
| Berco_A          |    11 |     0 |     9 |    12 |     4 |     6 |     8 |
| Berco_B          |     8 |     9 |     0 |     9 |     5 |     3 |     5 |
| Centro_Logistico |     3 |    12 |     9 |     0 |     8 |     6 |     4 |
| Patio_1          |     7 |     4 |     5 |     8 |     0 |     2 |     4 |
| Patio_2          |     5 |     6 |     3 |     6 |     2 |     0 |     2 |
| Patio_3          |     7 |     8 |     5 |     4 |     4 |     2 |     0 |


Custo do Floyd-Warshall
|   V |   V³ |   verificações |   melhorias |
|-----|------|----------------|-------------|
|   7 |  343 |            343 |          46 |


Dijkstra de Berco_A x linha da matriz
| destino          |   Dijkstra |   Floyd-Warshall | ok   |
|------------------|------------|------------------|------|
| Alfandega        |         11 |               11 | ok   |
| Berco_A          |          0 |                0 | ok   |
| Berco_B          |          9 |                9 | ok   |
| Centro_Logistico |         12 |               12 | ok   |
| Patio_1          |          4 |                4 | ok   |
| Patio_2          |          6 |                6 | ok   |
| Patio_3          |          8 |                8 | ok   |


Validação com Dijkstra
| teste               | entrada                       | esperado   | obtido   | ok   |
|---------------------|-------------------------------|------------|----------|------|
| linha inteira igual | dijkstra == matriz['Berco_A'] | True       | True     | ok   |



Componentes por limite
|   limite |   arestas ativas |   componentes | grupos                                  |
|----------|------------------|---------------|-----------------------------------------|
|        2 |                2 |             5 | {Alf} {BeA} {BeB} {CeL} {Pa1, Pa2, Pa3} |
|        3 |                4 |             3 | {Alf, CeL} {BeA} {BeB, Pa1, Pa2, Pa3}   |
|        4 |                6 |             1 | {Alf, BeA, BeB, CeL, Pa1, Pa2, Pa3}     |
|        5 |                7 |             1 | {Alf, BeA, BeB, CeL, Pa1, Pa2, Pa3}     |
|        6 |                8 |             1 | {Alf, BeA, BeB, CeL, Pa1, Pa2, Pa3}     |
|        8 |               10 |             1 | {Alf, BeA, BeB, CeL, Pa1, Pa2, Pa3}     |


Conexões cuja falta parte a rede
|   limite |   arestas ativas |   críticas | quais                                           |
|----------|------------------|------------|-------------------------------------------------|
|        4 |                6 |          6 | BeA-Pa1 BeB-Pa2 Pa1-Pa2 Pa2-Pa3 Pa3-CeL Alf-CeL |
|        6 |                8 |          2 | BeA-Pa1 Pa1-Pa2                                 |

