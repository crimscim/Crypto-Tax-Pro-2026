"""Enkel røyktest: sjekker at alle Python-filer i repoets rotmappe har gyldig syntaks.

Testen importerer eller kjører ikke koden (så uendelige løkker eller utskrifter
utløses aldri). Den bruker bare Pythons innebygde `compile()`.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_python_filer_kompilerer():
    filer = sorted(ROOT.glob("*.py"))
    assert filer, "Fant ingen Python-filer i rotmappen"
    for fil in filer:
        kilde = fil.read_text(encoding="utf-8")
        compile(kilde, str(fil), "exec")
