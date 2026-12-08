from utils import Trie, print_table, print_tests

CATALOG = {
    "carro": 50,
    "carta": 80,
    "cartaz": 20,
    "casa": 90,
    "casaco": 80,
    "cama": 10,
    "cabo": 80,
    "bola": 40
}

trie = Trie()
for word, frequency in CATALOG.items():
    trie.insert(word, frequency)

print_tests(
    title="starts_with",
    cases=[
        ("prefixo existe", "starts_with('car')", True, trie.starts_with("car")),
        ("prefixo não existe", "starts_with('cax')", False, trie.starts_with("cax")),
    ]
)

print_tests(
    title="autocomplete(prefix, k)",
    cases=[
        ("inexistente", "autocomplete('xyz', 3)", [], trie.autocomplete("xyz", 3)),
        ("menos que k", "autocomplete('car', 10)", ["carro", "carta", "cartaz"], trie.autocomplete("car", 10)),
        ("mais que k", "autocomplete('ca', 3)", ["cabo", "cama", "carro"], trie.autocomplete("ca", 3)),
        ("k = 0", "autocomplete('ca', 0)", [], trie.autocomplete("ca", 0)),
        ("determinismo", "duas chamadas iguais", True, trie.autocomplete("ca", 5) == trie.autocomplete("ca", 5))
    ]
)

rows = []
for k in (1, 3, 5, 6):
    alphabetic = trie.autocomplete("ca", k)
    visited_alphabetic = trie.visited
    popular = trie.autocomplete_by_frequency("ca", k)
    rows.append([k, ", ".join(alphabetic), visited_alphabetic, ", ".join(popular), trie.visited])
print_table(
    title="alfabético x frequência (prefixo 'ca')",
    rows=rows,
    headers=["k", "alfabético", "nós (alfab.)", "por frequência", "nós (frequência)"]
)

rows = []
for position, word in enumerate(trie.autocomplete_by_frequency("ca", 8), 1):
    rows.append([position, word, CATALOG[word], len(word)])
print_table(
    "desempate: (-frequência, tamanho, palavra)",
    rows,
    ["posição", "palavra", "frequência", "tamanho"]
)
