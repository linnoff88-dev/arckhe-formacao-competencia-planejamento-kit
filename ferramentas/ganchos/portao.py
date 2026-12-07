#!/usr/bin/env python3
"""portao.py — gancho PreToolUse: nada de código antes do OK no plano.

O Claude Code chama este script antes de cada Write/Edit, mandando um JSON no stdin
(tool_name, tool_input.file_path, cwd…). Regras:
  - escrever em planos/, war-games/ ou handoffs/ pode sempre (é onde se planeja),
    menos o planos/APROVADO: o OK é da pessoa, que roda o aprovar.py;
  - escrever em qualquer outro lugar só se planos/APROVADO existir E o plano aprovado
    ainda tiver a mesma impressão digital (sha256) de quando você aprovou.
Bloqueia saindo com código 2: o Claude Code não grava e mostra o motivo (stderr) ao agente.
Não cobre escrita pelo terminal (Bash, python -c): é um portão contra pressa, não um cofre.
"""
import hashlib
import json
import os
import sys
from pathlib import Path

LIVRES = ("planos/", "war-games/", "handoffs/")


def bloqueia(motivo):
    print(f"Portão fechado: {motivo}", file=sys.stderr)
    sys.exit(2)


def main():
    dados = json.load(sys.stdin)
    entrada = dados.get("tool_input", {})
    alvo = entrada.get("file_path") or entrada.get("notebook_path")
    if not alvo:
        return 0
    raiz = Path(os.environ.get("CLAUDE_PROJECT_DIR") or dados.get("cwd") or ".").resolve()
    caminho = (raiz / alvo).resolve() if not os.path.isabs(alvo) else Path(alvo).resolve()
    try:
        rel = caminho.relative_to(raiz).as_posix()
    except ValueError:
        bloqueia(f"{alvo} fica fora do projeto.")
    if rel == "planos/APROVADO":
        bloqueia("o OK é da pessoa: só ela grava planos/APROVADO, rodando python3 ferramentas/aprovar.py.")
    if rel.startswith(LIVRES):
        return 0
    aprovado = raiz / "planos" / "APROVADO"
    if not aprovado.exists():
        bloqueia(f"nenhum plano aprovado, então não escrevo {rel}. Grave o plano em planos/ "
                 "e peça o OK da pessoa (ela roda: python3 ferramentas/aprovar.py planos/<plano>.md).")
    campos = dict(l.split(": ", 1) for l in aprovado.read_text(encoding="utf-8").splitlines() if ": " in l)
    plano = raiz / campos.get("plano", "")
    if not plano.is_file():
        bloqueia(f"o plano aprovado ({campos.get('plano')}) não existe mais.")
    if hashlib.sha256(plano.read_bytes()).hexdigest() != campos.get("sha256"):
        bloqueia(f"{campos['plano']} mudou depois do OK. Mostre a mudança e peça o OK de novo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
