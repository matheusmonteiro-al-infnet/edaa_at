from math import comb
from utils import Trie, print_table, print_tests

WORDS = ["bala", "bola", "bolo", "boneca", "cola", "mola", "sapato", "sapo", "pato", "cachorro", "carro"]
trie = Trie(WORDS)

def run(query, limit=5):
    word = trie.autocorrect(query, limit)
    report = trie.report
    return [
        query,
        word,
        report["method"],
        ", ".join(report["candidates"]),
        "SIM" if report["pruned"] else "NÃO", report["visited"]
    ]

HEADERS = ["consulta", "correção", "método", "candidatas", "poda?", "nós visitados"]

print_tests("autocorrect",
    [
        ("existe", "autocorrect('bola')", "bola", trie.autocorrect("bola")),
        ("1 letra trocada", "autocorrect('bolu')", "bola", trie.autocorrect("bolu")),
        ("letra inicial trocada", "autocorrect('tola')", "bola", trie.autocorrect("tola")),
        ("sem substituição: prefixo", "autocorrect('sapat')", "sapato", trie.autocorrect("sapat")),
        ("2 erros: cai no prefixo", "autocorrect('boxxxa')", "bola", trie.autocorrect("boxxxa")),
    ]
)
print_table(
    "Como cada resposta saiu",
    [run(q) for q in ("bola", "bolu", "tola", "sapat", "boxxxa")],
    HEADERS
)

print_table(
    "consequências da ordem escolhida",
    [run(q) for q in ("sapa", "zzz")],
    HEADERS
)

rows = []
for limit in (1, 2, 5):
    rows.append([limit] + run("xola", limit))
print_table(
    "Poda por max_candidates",
    rows,
    ["max_candidates"] + HEADERS
)

print_table(
    "Empates resolvidos pela regra",
    [run(q) for q in ("bolx", "xola", "bxla")],
    HEADERS
)

print_table(
    "Empate de prefixo decidido pelo Levenshtein",
    [[limit] + run("cxxrro", limit) for limit in (5, 1)],
    ["max_candidates"] + HEADERS
)

ALPHABET = 26
rows = []
for length in (4, 8, 12):
    rows.append([length] + [comb(length, e) * (ALPHABET - 1) ** e for e in (1, 2, 3)])
print_table(
    "Strings que a enumeração teria de testar (A = 26)",
    rows,
    ["m", "1 erro", "2 erros", "3 erros"]
)