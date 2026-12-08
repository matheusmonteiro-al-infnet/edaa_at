from utils import Trie, print_table, print_tests

WORDS = ["carro", "casa", "car", "bola", "carro", "casaco", "bolo", "ave"]

trie = Trie(["carro"])
print_tests(
    title="Prefixo não é palavra",
    cases=[
        ("caminho existe", "starts_with('car')", True, trie.starts_with("car")),
        ("mas não é palavra", "contains('car')", False, trie.contains("car")),
        ("palavra inteira", "contains('carro')", True, trie.contains("carro")),
        ("além da palavra", "contains('carros')", False, trie.contains("carros")),
        ("palavra vazia", "contains('')", False, trie.contains(""))
    ]
)
trie.insert("car")
print_tests(
    title="Depois de inserir 'car'",
    cases=[
        ("agora é palavra", "contains('car')", True, trie.contains("car")),
        ("'carro' continua", "contains('carro')", True, trie.contains("carro")),
        ("'ca' segue só prefixo", "contains('ca')", False, trie.contains("ca")),
    ]
)

trie = Trie(WORDS)
words, pruned = trie.list_words()
print_table(
    title="list_words em ordem lexicográfica",
    rows=[
        ["ordem de inserção", ", ".join(WORDS)],
        ["list_words()", ", ".join(words)]
    ],
    headers=["", "palavras"]
)

for word in WORDS:
    trie.insert(word)
words, pruned = trie.list_words()
print_tests(
    title="Sem perdas e sem duplicações",
    cases=[
        ("nada se perdeu", "set(list_words())", True, set(words) == set(WORDS)),
        ("nada de duplicado", "len(list_words())", len(set(WORDS)), len(words)),
        ("em ordem", "== sorted(set(WORDS))", True, words == sorted(set(WORDS))),
        ("toda palavra é achada", "contains em todas", True, all(trie.contains(w) for w in WORDS))
    ]
)

rows = []
for limit in (None, 1, 3, 5, 7, 10):
    words, pruned = trie.list_words(limit)
    rows.append([
        "sem limite" if limit is None else limit,
        len(words), "SIM" if pruned else "NÃO",
        trie.visited, ", ".join(words)
    ])
print_table(
    title="limite k: quando a poda foi aplicada",
    rows=rows,
    headers=["k", "devolvidas", "poda?", "nós visitados", "palavras"]
)
