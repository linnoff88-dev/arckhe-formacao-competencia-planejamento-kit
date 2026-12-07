#!/usr/bin/env python3
"""arquivar.py — gancho PostToolUse: toda versão de plano ganha uma cópia datada.

O Claude Code chama este script DEPOIS de cada Write/Edit, com o JSON da ferramenta no stdin.
Se o arquivo gravado for um plano (planos/*.md ou planos/*.html, fora de planos/arquivo/),
copia para planos/arquivo/AAAA-MM-DD-HHMM-<nome> (o log, <slug>-log.md, fica de fora). Assim dá para comparar o plano de hoje
com o de semana passada e criticar decisões antigas. Nunca bloqueia (sai sempre 0).
"""
import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path


def main():
    dados = json.load(sys.stdin)
    alvo = dados.get("tool_input", {}).get("file_path")
    if not alvo:
        return 0
    raiz = Path(os.environ.get("CLAUDE_PROJECT_DIR") or dados.get("cwd") or ".").resolve()
    caminho = (raiz / alvo).resolve()
    try:
        rel = caminho.relative_to(raiz / "planos")
    except ValueError:
        return 0
    if rel.parts[0] == "arquivo" or caminho.suffix not in (".md", ".html") or not caminho.is_file():
        return 0
    if caminho.stem.endswith("-log"):  # o log da execução muda a cada passo: não é versão de plano
        return 0
    destino = raiz / "planos" / "arquivo" / f"{datetime.now():%Y-%m-%d-%H%M}-{caminho.name}"
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(caminho, destino)
    print(f"arquivado: {destino.relative_to(raiz).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
