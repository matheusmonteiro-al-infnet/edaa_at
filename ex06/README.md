
autocorrect
| teste                     | entrada               | esperado   | obtido   | ok   |
|---------------------------|-----------------------|------------|----------|------|
| existe                    | autocorrect('bola')   | bola       | bola     | ok   |
| 1 letra trocada           | autocorrect('bolu')   | bola       | bola     | ok   |
| letra inicial trocada     | autocorrect('tola')   | bola       | bola     | ok   |
| sem substituição: prefixo | autocorrect('sapat')  | sapato     | sapato   | ok   |
| 2 erros: cai no prefixo   | autocorrect('boxxxa') | bola       | bola     | ok   |



Como cada resposta saiu
| consulta   | correção   | método          | candidatas         | poda?   |   nós visitados |
|------------|------------|-----------------|--------------------|---------|-----------------|
| bola       | bola       | existe          | bola               | NÃO     |               4 |
| bolu       | bola       | 1 substituição  | bola, bolo         | NÃO     |              17 |
| tola       | bola       | 1 substituição  | bola, cola, mola   | NÃO     |              15 |
| sapat      | sapato     | prefixo 'sapat' | sapato             | NÃO     |              16 |
| boxxxa     | bola       | prefixo 'bo'    | bola, bolo, boneca | NÃO     |              20 |


consequências da ordem escolhida
| consulta   | correção   | método         | candidatas                         | poda?   |   nós visitados |
|------------|------------|----------------|------------------------------------|---------|-----------------|
| sapa       | sapo       | 1 substituição | sapo                               | NÃO     |              13 |
| zzz        | bala       | prefixo ''     | bala, bola, bolo, boneca, cachorro | SIM     |              30 |


Poda por max_candidates
|   max_candidates | consulta   | correção   | método         | candidatas       | poda?   |   nós visitados |
|------------------|------------|------------|----------------|------------------|---------|-----------------|
|                1 | xola       | bola       | 1 substituição | bola             | SIM     |               9 |
|                2 | xola       | bola       | 1 substituição | bola, cola       | SIM     |              13 |
|                5 | xola       | bola       | 1 substituição | bola, cola, mola | NÃO     |              15 |


Empates resolvidos pela regra
| consulta   | correção   | método         | candidatas       | poda?   |   nós visitados |
|------------|------------|----------------|------------------|---------|-----------------|
| bolx       | bola       | 1 substituição | bola, bolo       | NÃO     |              17 |
| xola       | bola       | 1 substituição | bola, cola, mola | NÃO     |              15 |
| bxla       | bala       | 1 substituição | bala, bola       | NÃO     |              12 |


Empate de prefixo decidido pelo Levenshtein
|   max_candidates | consulta   | correção   | método      | candidatas            | poda?   |   nós visitados |
|------------------|------------|------------|-------------|-----------------------|---------|-----------------|
|                5 | cxxrro     | carro      | prefixo 'c' | cachorro, carro, cola | NÃO     |              22 |
|                1 | cxxrro     | cachorro   | prefixo 'c' | cachorro              | SIM     |              19 |


Strings que a enumeração teria de testar (A = 26)
|   m |   1 erro |   2 erros |   3 erros |
|-----|----------|-----------|-----------|
|   4 |      100 |      3750 |     62500 |
|   8 |      200 |     17500 |    875000 |
|  12 |      300 |     41250 |   3437500 |
