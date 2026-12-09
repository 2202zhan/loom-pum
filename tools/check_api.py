#!/usr/bin/env python3
"""Ищет в .loom-файле функции, модификаторы и вызовы библиотек, которых нет ни в одном демо из docs/.

Запуск: python3 tools/check_api.py examples/catch-up/documents/main.loom
Совпадение по имени не гарантирует, что аргументы верные: это сигнал «проверить», а не компилятор.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STRING = re.compile(r'"(?:\\.|[^"\\])*"')
COMMENT = re.compile(r"//[^\n]*")
MODIFIER = re.compile(r"\.([a-zA-Z_][a-zA-Z0-9_]*)\s*[({]")
CALL = re.compile(r"(?<![.\w])([a-zA-Z_][a-zA-Z0-9_]*)\s*\(")
LIBCALL = re.compile(r"\b((?:telegram|inbox|store|ui|time|p2d|g3d|events|journal|finder)(?:\.[a-zA-Z]+)+)\s*\(")


def clean(text):
    return STRING.sub('""', COMMENT.sub("", text))


def names(text):
    t = clean(text)
    return set(MODIFIER.findall(t)), set(CALL.findall(t)), set(LIBCALL.findall(t))


known_mod, known_call, known_lib = set(), set(), set()
# Эталон: официальные демо + наш код, который уже проверен в живом Telegram.
VERIFIED = [ROOT / "examples" / "chat-stats" / "v1" / "main.loom"]
for p in list((ROOT / "docs").rglob("*.loom")) + VERIFIED:
    m, c, l = names(p.read_text(encoding="utf-8"))
    known_mod |= m
    known_call |= c
    known_lib |= l

bad = 0
for arg in sys.argv[1:]:
    text = Path(arg).read_text(encoding="utf-8")
    own = set(re.findall(r"\b(?:func|component|async func)\s+([a-zA-Z_]\w*)", text))
    mods, calls, libs = names(text)
    unknown = sorted({f".{m}" for m in mods - known_mod} | {c for c in calls - known_call - own} | {l for l in libs - known_lib})
    if unknown:
        bad += 1
        print(f"{arg}: нет в демо → {', '.join(unknown)}")
    else:
        print(f"ok {arg}")
sys.exit(1 if bad else 0)
