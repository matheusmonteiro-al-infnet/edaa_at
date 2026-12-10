```mermaid
graph LR
Centro -->|18| Botafogo
Centro -->|16| Tijuca
Centro -->|34| Madureira
Botafogo -->|10| Copacabana
Botafogo -->|14| Ipanema
Botafogo -->|20| Centro
Tijuca -->|18| Centro
Tijuca -->|26| Madureira
Tijuca -->|22| Botafogo
Madureira -->|30| Tijuca
Madureira -->|35| Centro
Madureira -->|28| Jacarepagua
Copacabana -->|9| Ipanema
Copacabana -->|12| Botafogo
Copacabana -->|28| Centro
Ipanema -->|10| Copacabana
Ipanema -->|16| Botafogo
Ipanema -->|30| Barra
Barra -->|16| Jacarepagua
Barra -->|32| Ipanema
Barra -->|40| Centro
Jacarepagua -->|18| Barra
Jacarepagua -->|26| Madureira
```

Consultas de adjacência
| de        | para        |   minutos |
|-----------|-------------|-----------|
| Centro    | Botafogo    |        18 |
| Centro    | Madureira   |        34 |
| Centro    | Tijuca      |        16 |
| Madureira | Centro      |        35 |
| Madureira | Jacarepagua |        28 |
| Madureira | Tijuca      |        30 |


Minutos do hub até cada entrega
| hub    |   Copacabana |   Ipanema |   Tijuca |   Madureira |   Jacarepagua |   Botafogo |
|--------|--------------|-----------|----------|-------------|---------------|------------|
| Barra  |           42 |        32 |       56 |          42 |            16 |         48 |
| Centro |           28 |        32 |       16 |          34 |            62 |         18 |


Rota da heurística a partir de cada hub
| hub    |   tempo total |   entregas atrasadas |   minutos de atraso |
|--------|---------------|----------------------|---------------------|
| Barra  |           210 |                    1 |                 132 |
| Centro |           238 |                    1 |                 165 |


Hub escolhido
| hub inicial   |
|---------------|
| Barra         |


Dijkstra de cada ponto x Floyd-Warshall
| abordagem                | trabalho         |
|--------------------------|------------------|
| 8 x Dijkstra             | 184 relaxamentos |
| Floyd-Warshall           | 512 verificações |
| avaliações de score, até | 21 por rota      |


travel_cost
| teste                   | entrada                         | esperado                               | obtido                                 | ok   |
|-------------------------|---------------------------------|----------------------------------------|----------------------------------------|------|
| custo                   | travel_cost('Centro', 'Barra')  | 62                                     | 62                                     | ok   |
| caminho                 | mesmo par                       | Centro -> Botafogo -> Ipanema -> Barra | Centro -> Botafogo -> Ipanema -> Barra | ok   |
| sem caminho (mão única) | travel_cost('Tijuca', 'Centro') | (inf, None)                            | (inf, None)                            | ok   |
| bairro inexistente      | travel_cost('Centro', 'Lapa')   | (inf, None)                            | (inf, None)                            | ok   |



Log de execução (saída de Barra, 09:00)
|   decisão | entrega     |   prioridade |   t antes |   custo |   espera |   t depois | hora   | janela   | status     | score (atrasa, min/prio, fim)   |
|-----------|-------------|--------------|-----------|---------|----------|------------|--------|----------|------------|---------------------------------|
|         1 | Ipanema     |            5 |         0 |      32 |        0 |         32 | 09:32  | 25-75    | no prazo   | (0, 6.4, 75)                    |
|         2 | Copacabana  |            4 |        32 |      10 |        0 |         42 | 09:42  | 10-45    | no prazo   | (0, 2.5, 45)                    |
|         3 | Botafogo    |            2 |        42 |      12 |        0 |         54 | 09:54  | 20-70    | no prazo   | (0, 6.0, 70)                    |
|         4 | Madureira   |            3 |        54 |      54 |        0 |        108 | 10:48  | 60-130   | no prazo   | (0, 18.0, 130)                  |
|         5 | Jacarepagua |            2 |       108 |      28 |        0 |        136 | 11:16  | 80-150   | no prazo   | (0, 14.0, 150)                  |
|         6 | Tijuca      |            3 |       136 |      56 |        0 |        192 | 12:12  | 15-60    | ATRASO 132 | (1, 18.7, 60)                   |


Rota e tempo total
| item              | valor                                                                                                             |
|-------------------|-------------------------------------------------------------------------------------------------------------------|
| rota              | Barra -> Ipanema -> Copacabana -> Botafogo -> Centro -> Madureira -> Jacarepagua -> Madureira -> Tijuca -> Centro |
| retorno ao hub    | Centro                                                                                                            |
| tempo total (min) | 210                                                                                                               |
| chegada           | 12:30                                                                                                             |


Entregas fora da janela
| bairro   | chegada   |   atraso (min) |
|----------|-----------|----------------|
| Tijuca   | 12:12     |            132 |


Bairro sem acesso não quebra o algoritmo
| teste           | entrada              | esperado   | obtido     | ok   |
|-----------------|----------------------|------------|------------|------|
| fica registrada | sem vias para Tijuca | ['Tijuca'] | ['Tijuca'] | ok   |
| as outras saem  | entregas feitas      | 5          | 5          | ok   |



Heurística x ótimo (saindo de Barra)
| método                   |   tempo total |   atrasadas |   min de atraso | ordem                                                    |
|--------------------------|---------------|-------------|-----------------|----------------------------------------------------------|
| heurística gulosa        |           210 |           1 |             132 | Ipanema Copacabana Botafogo Madureira Jacarepagua Tijuca |
| força bruta (720 ordens) |           162 |           1 |              30 | Ipanema Copacabana Botafogo Tijuca Madureira Jacarepagua |


Determinismo
| teste      | entrada                       | esperado   | obtido   | ok   |
|------------|-------------------------------|------------|----------|------|
| mesma rota | arestas e entregas invertidas | True       | True     | ok   |
| mesmo log  | linha por linha               | True       | True     | ok   |


