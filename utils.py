from tabulate import tabulate

def print_table(title: str, rows: list, headers: list = None, floatfmt=".2f") -> None:
    if rows and isinstance(rows[0], dict):
        if headers is None:
            headers = list(rows[0])
        rows = [[row[name] for name in headers] for row in rows]
    print(f"\n{title}")
    print(tabulate(rows, headers=headers, tablefmt="github", floatfmt=floatfmt))
    print()

def print_tests(title: str, cases: list) -> None:
    rows = []
    for name, given, expected, got in cases:
        rows.append([name, given, expected, got, "ok" if expected == got else "FALHOU"])
    print_table(title, rows, ["teste", "entrada", "esperado", "obtido", "ok"])
    print()
