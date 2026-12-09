#!/usr/bin/env python3
"""Собирает docs/TELEGRAM-API.md из всех .loom-файлов репозитория.

Для каждого вызова telegram.<ns>.<method>(...) и inbox.* находит:
- имена аргументов (по всем встреченным вызовам),
- режим из ApiFooter демо: live / once / progressive / sync,
- пример вызова и файлы, где он встречается.

Запуск: python3 tools/gen_telegram_api.py
"""
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "TELEGRAM-API.md"
CALL = re.compile(r"\b((?:telegram|inbox)\.[a-zA-Z]+\.[a-zA-Z]+)\(")
MODE = re.compile(r'"((?:telegram|inbox)\.[a-zA-Z]+\.[a-zA-Z]+) \(([a-z]+)\)"')


def balanced_args(text, start):
    """Возвращает строку аргументов от '(' на позиции start до парной ')'."""
    depth, i, quote = 0, start, None
    while i < len(text):
        c = text[i]
        if quote:
            if c == "\\":
                i += 1
            elif c == quote:
                quote = None
        elif c == '"':
            quote = c
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
            if depth == 0:
                return text[start + 1:i]
        i += 1
    return ""


def top_level_names(args):
    """Имена именованных аргументов верхнего уровня: name: value."""
    names, depth, quote, token = [], 0, None, ""
    for c in args:
        if quote:
            if c == quote:
                quote = None
            continue
        if c == '"':
            quote = c
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif depth == 0 and c == ",":
            token = ""
            continue
        if depth == 0 and c == ":" and re.fullmatch(r"\s*[a-zA-Z_]+\s*", token):
            names.append(token.strip())
        token += c
    return names


apis = defaultdict(lambda: {"args": [], "modes": set(), "files": set(), "example": ""})
for path in sorted(ROOT.rglob("*.loom")):
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT).as_posix()
    for m in MODE.finditer(text):
        apis[m.group(1)]["modes"].add(m.group(2))
    for m in CALL.finditer(text):
        if text[max(0, m.start() - 1)] == '"':
            continue  # это строка в ApiFooter, а не вызов
        name = m.group(1)
        args = balanced_args(text, m.end() - 1)
        entry = apis[name]
        for a in top_level_names(args):
            if a not in entry["args"]:
                entry["args"].append(a)
        entry["files"].add(rel)
        if not entry["example"] or len(args) < len(entry["example"]):
            entry["example"] = f"{name}({' '.join(args.split())})"

by_ns = defaultdict(list)
for name in sorted(apis):
    lib, ns, _ = name.split(".")
    by_ns[f"{lib}.{ns}"].append(name)

lines = [
    "# Telegram API для Loom (сгенерировано)",
    "",
    "Файл собран скриптом `tools/gen_telegram_api.py` из всех демо в репозитории. Руками его не правят: после новых демо скрипт запускают заново.",
    "",
    "**Режимы** (из подвала ApiFooter в демо): `live` — подписка, слот обновляется сам; `once` — разовый запрос; "
    "`progressive` — приходит частями (смотреть `status` / `isFinal`); `sync` — синхронный ответ из локального кэша.",
    "",
    "**Общий паттерн**: `state x = \"__loading__\" from telegram.ns.method(...)`. Значение `\"__loading__\"` означает, что идёт загрузка, `nil` — ошибка или нет доступа, "
    "дальше идут данные. Списки обычно лежат в `{items, hasEarlier, nextCursor}`; для следующей страницы подставить `cursor = x.nextCursor` и сбросить `x = \"__loading__\"`. "
    "Если аргумент-слот меняется, источник перезапрашивается сам. При паузе чтения приходит `x.status == \"suspended\"` и `x.reason`.",
    "",
    f"Всего методов: **{len(apis)}** в {len(by_ns)} пространствах имён.",
    "",
]
for ns in sorted(by_ns):
    lines += [f"## `{ns}`", "", "| Метод | Режим | Аргументы | Где встречается |", "|---|---|---|---|"]
    for name in by_ns[ns]:
        e = apis[name]
        mode = ", ".join(sorted(e["modes"])) or "?"
        args = ", ".join(e["args"]) or "—"
        files = ", ".join(f"`{Path(f).stem}`" for f in sorted(e["files"])) or "только в ApiFooter"
        lines.append(f"| `{name.split('.')[-1]}` | {mode} | {args} | {files} |")
    lines.append("")
    lines.append("<details><summary>Примеры вызовов</summary>")
    lines.append("")
    lines.append("```loom")
    for name in by_ns[ns]:
        if apis[name]["example"]:
            lines.append(apis[name]["example"])
    lines.append("```")
    lines.append("</details>")
    lines.append("")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"{len(apis)} methods, {len(by_ns)} namespaces -> {OUT.relative_to(ROOT)}")
