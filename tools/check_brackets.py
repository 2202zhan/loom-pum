#!/usr/bin/env python3
"""Проверка скобок и строк в .loom-файлах (с учётом интерполяции \\( ... ) и тройных кавычек).

Запуск: python3 tools/check_brackets.py file.loom [...]
Это только грубая синтаксическая проверка, а не компилятор Loom.
"""
import sys

PAIRS = {")": "(", "]": "[", "}": "{"}


def check(path):
    t = open(path, encoding="utf-8").read()
    # Стек контекстов: ("code", None) или ("str", '"' / '"""') или ("interp", None)
    ctx = [("code", None)]
    brackets = []  # (char, line, "interp" для скобки, открывшей \\( )
    i, line = 0, 1
    while i < len(t):
        c = t[i]
        kind, q = ctx[-1]
        if c == "\n":
            line += 1
        if kind == "str":
            if c == "\\" and t[i + 1:i + 2] == "(":
                ctx.append(("interp", None))
                brackets.append(("(", line, "interp"))
                i += 2
                continue
            if c == "\\":
                i += 2
                continue
            if t.startswith(q, i):
                ctx.pop()
                i += len(q)
                continue
            i += 1
            continue
        # code или interp
        if t.startswith("//", i):
            j = t.find("\n", i)
            i = len(t) if j < 0 else j
            continue
        if t.startswith('"""', i):
            ctx.append(("str", '"""'))
            i += 3
            continue
        if c == '"':
            ctx.append(("str", '"'))
            i += 1
            continue
        if c in "([{":
            brackets.append((c, line, None))
        elif c in ")]}":
            if not brackets:
                return f"{path}:{line}: лишняя '{c}'"
            open_c, open_line, depth = brackets.pop()
            if open_c != PAIRS[c]:
                return f"{path}:{line}: '{c}' закрывает '{open_c}' со строки {open_line}"
            if depth == "interp":
                ctx.pop()  # конец интерполяции, назад в строку
        i += 1
    if len(ctx) > 1:
        return f"{path}: незакрытая строка или интерполяция ({ctx[-1][0]})"
    if brackets:
        c, ln, _ = brackets[-1]
        return f"{path}:{ln}: незакрытая '{c}'"
    return None


bad = 0
for p in sys.argv[1:]:
    err = check(p)
    print(err or f"ok {p}")
    bad += bool(err)
sys.exit(1 if bad else 0)
