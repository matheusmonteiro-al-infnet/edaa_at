
Prefixo não é palavra
| teste             | entrada            | esperado   | obtido   | ok   |
|-------------------|--------------------|------------|----------|------|
| caminho existe    | starts_with('car') | True       | True     | ok   |
| mas não é palavra | contains('car')    | False      | False    | ok   |
| palavra inteira   | contains('carro')  | True       | True     | ok   |
| além da palavra   | contains('carros') | False      | False    | ok   |
| palavra vazia     | contains('')       | False      | False    | ok   |



Depois de inserir 'car'
| teste                 | entrada           | esperado   | obtido   | ok   |
|-----------------------|-------------------|------------|----------|------|
| agora é palavra       | contains('car')   | True       | True     | ok   |
| 'carro' continua      | contains('carro') | True       | True     | ok   |
| 'ca' segue só prefixo | contains('ca')    | False      | False    | ok   |



list_words em ordem lexicográfica
|                   | palavras                                         |
|-------------------|--------------------------------------------------|
| ordem de inserção | carro, casa, car, bola, carro, casaco, bolo, ave |
| list_words()      | ave, bola, bolo, car, carro, casa, casaco        |


Sem perdas e sem duplicações
| teste                 | entrada               |   esperado |   obtido | ok   |
|-----------------------|-----------------------|------------|----------|------|
| nada se perdeu        | set(list_words())     |       True |     True | ok   |
| nada de duplicado     | len(list_words())     |          7 |        7 | ok   |
| em ordem              | == sorted(set(WORDS)) |       True |     True | ok   |
| toda palavra é achada | contains em todas     |       True |     True | ok   |



limite k: quando a poda foi aplicada
| k          |   devolvidas | poda?   |   nós visitados | palavras                                  |
|------------|--------------|---------|-----------------|-------------------------------------------|
| sem limite |            7 | NÃO     |              18 | ave, bola, bolo, car, carro, casa, casaco |
| 1          |            1 | SIM     |               8 | ave                                       |
| 3          |            3 | SIM     |              12 | ave, bola, bolo                           |
| 5          |            5 | SIM     |              16 | ave, bola, bolo, car, carro               |
| 7          |            7 | NÃO     |              18 | ave, bola, bolo, car, carro, casa, casaco |
| 10         |            7 | NÃO     |              18 | ave, bola, bolo, car, carro, casa, casaco |
