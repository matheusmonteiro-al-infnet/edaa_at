
Casos explícitos
| teste           | entrada     | esperado             | obtido               | ok   |
|-----------------|-------------|----------------------|----------------------|------|
| vazia: contains | contains(5) | False                | False                | ok   |
| vazia: delete   | delete(5)   | False                | False                | ok   |
| inexistente     | delete(99)  | False                | False                | ok   |
| heap intacta    | data        | [50, 30, 40, 10, 20] | [50, 30, 40, 10, 20] | ok   |
| elemento        | delete(7)   | True                 | True                 | ok   |
| ficou vazia     | len()       | 0                    | 0                    | ok   |



A heap continua válida após cada delete
| operação   | lista interna                        | válida?   |   comparações |   trocas |
|------------|--------------------------------------|-----------|---------------|----------|
| (inicial)  | [90, 80, 70, 40, 50, 60, 65, 10, 20] | True      |             0 |        0 |
| delete(80) | [90, 50, 70, 40, 20, 60, 65, 10]     | True      |             5 |        1 |
| delete(90) | [70, 50, 65, 40, 20, 60, 10]         | True      |             6 |        2 |
| delete(10) | [70, 50, 65, 40, 20, 60]             | True      |             7 |        0 |
| delete(65) | [70, 50, 60, 40, 20]                 | True      |             4 |        0 |


Substituto que precisa subir
| momento    | lista interna                                       | válida?   |
|------------|-----------------------------------------------------|-----------|
| antes      | [100, 20, 99, 10, 15, 90, 95, 5, 8, 12, 13, 85, 89] | True      |
| delete(10) | [100, 89, 99, 20, 15, 90, 95, 5, 8, 12, 13, 85]     | True      |


Duplicatas: remove a de menor índice
| teste                  | entrada      | esperado   | obtido    | ok   |
|------------------------|--------------|------------|-----------|------|
| posições do 4 antes    | [5, 4, 4, 3] | [1, 2]     | [1, 2]    | ok   |
| saiu o do índice 1     | delete(4)    | [5, 3, 4]  | [5, 3, 4] | ok   |
| sobrou exatamente um 4 | count(4)     | 1          | 1         | ok   |
| heap válida            | [5, 3, 4]    | True       | True      | ok   |



100 deleções: comparações
|    n |   BinaryHeap |   por delete (simples) |   IndexedHeap |   por delete (indexada) |   guardados (simples) |   guardados (indexada) |
|------|--------------|------------------------|---------------|-------------------------|-----------------------|------------------------|
| 1000 |        49221 |                 492.21 |           342 |                    3.42 |                   900 |                   1800 |
| 2000 |       104336 |                1043.36 |           295 |                    2.95 |                  1900 |                   3800 |
| 4000 |       196939 |                1969.39 |           319 |                    3.19 |                  3900 |                   7800 |
| 8000 |       419502 |                4195.02 |           281 |                    2.81 |                  7900 |                  15800 |
