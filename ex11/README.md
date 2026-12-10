
```mermaid
graph LR
A ---|4| B
A ---|4| C
B ---|2| C
B ---|5| D
C ---|5| D
C ---|7| E
D ---|2| E
D ---|6| F
E ---|2| F
E ---|4| G
F ---|4| H
G ---|3| H
G ---|5| I
H ---|5| I
```

Prim a partir de A
|   passo | aresta escolhida   |   peso |   custo acumulado | vértices na árvore   |
|---------|--------------------|--------|-------------------|----------------------|
|       1 | A - B              |      4 |                 4 | A B                  |
|       2 | B - C              |      2 |                 6 | A B C                |
|       3 | B - D              |      5 |                11 | A B C D              |
|       4 | D - E              |      2 |                13 | A B C D E            |
|       5 | E - F              |      2 |                15 | A B C D E F          |
|       6 | E - G              |      4 |                19 | A B C D E F G        |
|       7 | G - H              |      3 |                22 | A B C D E F G H      |
|       8 | G - I              |      5 |                27 | A B C D E F G H I    |

```mermaid
graph LR
A ---|4| B
B ---|2| C
B ---|5| D
D ---|2| E
E ---|2| F
E ---|4| G
G ---|3| H
G ---|5| I
```

É árvore geradora
| teste                | entrada               |   esperado |   obtido | ok   |
|----------------------|-----------------------|------------|----------|------|
| alcança todos        | componentes da árvore |          1 |        1 | ok   |
| todos os vértices    | nº de vértices        |          9 |        9 | ok   |
| sem ciclo: E = V - 1 | nº de arestas         |          8 |        8 | ok   |
| custo total          | soma das arestas      |         27 |       27 | ok   |



Grafo não conexo
| start   |   arestas na MST |   custo | grafo conexo?   | inalcançáveis     |
|---------|------------------|---------|-----------------|-------------------|
| A       |                8 |      27 | False           | X Y Z             |
| X       |                2 |       3 | False           | A B C D E F G H I |


Determinismo
| teste                               | entrada            |   esperado |   obtido | ok   |
|-------------------------------------|--------------------|------------|----------|------|
| mesmas arestas                      | arestas invertidas |       True |     True | ok   |
| mesmo custo saindo de outro vértice | prim('I')          |         27 |       27 | ok   |


