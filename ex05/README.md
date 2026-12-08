
starts_with
| teste              | entrada            | esperado   | obtido   | ok   |
|--------------------|--------------------|------------|----------|------|
| prefixo existe     | starts_with('car') | True       | True     | ok   |
| prefixo não existe | starts_with('cax') | False      | False    | ok   |



autocomplete(prefix, k)
| teste        | entrada                 | esperado                     | obtido                       | ok   |
|--------------|-------------------------|------------------------------|------------------------------|------|
| inexistente  | autocomplete('xyz', 3)  | []                           | []                           | ok   |
| menos que k  | autocomplete('car', 10) | ['carro', 'carta', 'cartaz'] | ['carro', 'carta', 'cartaz'] | ok   |
| mais que k   | autocomplete('ca', 3)   | ['cabo', 'cama', 'carro']    | ['cabo', 'cama', 'carro']    | ok   |
| k = 0        | autocomplete('ca', 0)   | []                           | []                           | ok   |
| determinismo | duas chamadas iguais    | True                         | True                         | ok   |



alfabético x frequência (prefixo 'ca')
|   k | alfabético                             |   nós (alfab.) | por frequência                           |   nós (frequência) |
|-----|----------------------------------------|----------------|------------------------------------------|--------------------|
|   1 | cabo                                   |              5 | casa                                     |                  0 |
|   3 | cabo, cama, carro                      |             10 | casa, cabo, carta                        |                  0 |
|   5 | cabo, cama, carro, carta, cartaz       |             13 | casa, cabo, carta, casaco, carro         |                  0 |
|   6 | cabo, cama, carro, carta, cartaz, casa |             15 | casa, cabo, carta, casaco, carro, cartaz |                 15 |


desempate: (-frequência, tamanho, palavra)
|   posição | palavra   |   frequência |   tamanho |
|-----------|-----------|--------------|-----------|
|         1 | casa      |           90 |         4 |
|         2 | cabo      |           80 |         4 |
|         3 | carta     |           80 |         5 |
|         4 | casaco    |           80 |         6 |
|         5 | carro     |           50 |         5 |
|         6 | cartaz    |           20 |         6 |
|         7 | cama      |           10 |         4 |
