#!/usr/bin/env python3
"""handoff.py — a passagem de turno entre sessões (e entre ferramentas: Claude Code, Codex…).

Uso:
  python3 ferramentas/handoff.py novo <assunto>   cria handoffs/AAAA-MM-DD-HHMM-<assunto>.md com as seções
                                                  vazias e aponta handoffs/latest.md para ele
  python3 ferramentas/handoff.py conferir         confere o handoff apontado pelo latest.md: seções
                                                  preenchidas e arquivos citados existindo

O agente preenche as seções (skill /handoff). Quem lê é a sessão seguinte (skill /prime).
"""
import re
import sys
from datetime import datetime
from pathlib import Path

SECOES = ["Objetivo", "Feito", "Decisões", "Falta", "Próxima ação", "Arquivos", "Não fazer"]
VAZIO = "(preencha)"
PASTA = Path("handoffs")


def novo(assunto):
    slug = re.sub(r"[^a-z0-9-]+", "-", assunto.lower()).strip("-") or "trabalho"
    PASTA.mkdir(exist_ok=True)
    arq = PASTA / f"{datetime.now():%Y-%m-%d-%H%M}-{slug}.md"
    corpo = f"# Handoff: {assunto}\n\n" + "".join(f"## {s}\n{VAZIO}\n\n" for s in SECOES)
    arq.write_text(corpo, encoding="utf-8")
    (PASTA / "latest.md").write_text(f"Mais recente: {arq.as_posix()}\n", encoding="utf-8")
    print(f"criado: {arq.as_posix()} (latest.md aponta para ele)")
    return 0


def conferir():
    latest = PASTA / "latest.md"
    if not latest.exists():
        print("FALTA: handoffs/latest.md não existe (rode: handoff.py novo <assunto>)")
        return 1
    m = re.search(r"Mais recente: (\S+)", latest.read_text(encoding="utf-8"))
    arq = Path(m.group(1)) if m else None
    if not arq or not arq.exists():
        print(f"FALTA: latest.md aponta para um arquivo que não existe ({arq})")
        return 1
    texto = arq.read_text(encoding="utf-8")
    erros = []
    for s in SECOES:
        bloco = re.search(rf"^## {s}\s*$(.*?)(?=^## |\Z)", texto, re.M | re.S)
        if not bloco or not bloco.group(1).strip() or VAZIO in bloco.group(1):
            erros.append(f"seção '{s}' vazia")
    arquivos = re.search(r"^## Arquivos\s*$(.*?)(?=^## |\Z)", texto, re.M | re.S)
    for caminho in re.findall(r"`([^`\s]+)`", arquivos.group(1) if arquivos else ""):
        if not Path(caminho).exists():
            erros.append(f"arquivo citado não existe: {caminho}")
    if erros:
        print(f"FALTA em {arq.as_posix()}:")
        for e in erros:
            print(f"  - {e}")
        return 1
    print(f"OK: {arq.as_posix()} com as {len(SECOES)} seções preenchidas e os arquivos citados existindo")
    return 0


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "novo":
        return novo(" ".join(sys.argv[2:]))
    if len(sys.argv) == 2 and sys.argv[1] == "conferir":
        return conferir()
    print(__doc__.strip())
    return 1


if __name__ == "__main__":
    sys.exit(main())
