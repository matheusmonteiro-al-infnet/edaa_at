
Push: estado, comparações e swaps por operação
| operação   | lista interna         |   peek() |   len() |   comparações |   swaps |
|------------|-----------------------|----------|---------|---------------|---------|
| push(5)    | [5]                   |        5 |       1 |             0 |       0 |
| push(3)    | [5, 3]                |        5 |       2 |             1 |       0 |
| push(8)    | [8, 3, 5]             |        8 |       3 |             1 |       1 |
| push(1)    | [8, 3, 5, 1]          |        8 |       4 |             1 |       0 |
| push(9)    | [9, 8, 5, 1, 3]       |        9 |       5 |             2 |       2 |
| push(2)    | [9, 8, 5, 1, 3, 2]    |        9 |       6 |             1 |       0 |
| push(7)    | [9, 8, 7, 1, 3, 2, 5] |        9 |       7 |             2 |       1 |


Pop: a raiz sai e a última folha desce
| operação   | lista interna      |   peek() |   len() antes |   len() depois |   comparações |   swaps |
|------------|--------------------|----------|---------------|----------------|---------------|---------|
| pop() -> 9 | [8, 5, 7, 1, 3, 2] |        8 |             7 |              6 |             4 |       1 |
| pop() -> 8 | [7, 5, 2, 1, 3]    |        7 |             6 |              5 |             2 |       1 |
| pop() -> 7 | [5, 3, 2, 1]       |        5 |             5 |              4 |             3 |       1 |
| pop() -> 5 | [3, 1, 2]          |        3 |             4 |              3 |             2 |       1 |
| pop() -> 3 | [2, 1]             |        2 |             3 |              2 |             1 |       0 |
| pop() -> 2 | [1]                |        1 |             2 |              1 |             0 |       0 |
| pop() -> 1 | []                 |          |             1 |              0 |             0 |       0 |


Esvaziar a heap ordena (heapsort)
| teste                 | entrada              | esperado              | obtido                | ok   |
|-----------------------|----------------------|-----------------------|-----------------------|------|
| max-heap: decrescente | pop() até esvaziar   | [9, 8, 7, 5, 3, 2, 1] | [9, 8, 7, 5, 3, 2, 1] | ok   |
| heap vazia: pop       | pop() em heap vazia  |                       |                       | ok   |
| heap vazia: peek      | peek() em heap vazia |                       |                       | ok   |
| heap vazia: len       | len() em heap vazia  | 0                     | 0                     | ok   |



Top-5 de um fluxo de 10000 números
| teste                      | entrada                 | esperado                            | obtido                              | ok   |
|----------------------------|-------------------------|-------------------------------------|-------------------------------------|------|
| (a) heap fixa de tamanho k | top_k_stream(stream, k) | [99988, 99988, 99985, 99969, 99966] | [99988, 99988, 99985, 99969, 99966] | ok   |
| (b) inserir tudo e extrair | top_k_all(stream, k)    | [99988, 99988, 99985, 99969, 99966] | [99988, 99988, 99985, 99969, 99966] | ok   |



Custo das duas estratégias (n = 10000, k = 5)
| estratégia                   |   comparações |   swaps |   descartados |   elementos guardados | tempo          | memória   |
|------------------------------|---------------|---------|---------------|-----------------------|----------------|-----------|
| (a) heap mínima de tamanho k |         10212 |      94 |          9945 |                     5 | O(n log k)     | O(k)      |
| (b) inserir tudo e extrair k |         18970 |    7536 |             0 |                 10000 | O(n + k log n) | O(n)      |
