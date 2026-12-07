#!/usr/bin/env python3
"""medir.py — quanto texto um setup do Claude Code põe na conversa antes de você pedir qualquer coisa.

Uso:  python3 ferramentas/medir.py <pasta do projeto> [<outra pasta> ...]

Conta o que entra no INÍCIO da sessão (CLAUDE.md, AGENTS.md importado, regras sem `paths:`,
nome + descrição de cada skill, comando e agente) e o que fica SOB DEMANDA (corpo das skills,
regras com `paths:`, corpo dos agentes e comandos). Tokens = caracteres / 4: é uma ESTIMATIVA
para comparar setups entre si. O número exato da sua sessão está no comando /context.
"""
import re
import sys
from pathlib import Path


def frontmatter(texto):
    """Devolve (campos do frontmatter, corpo)."""
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", texto, re.S)
    if not m:
        return {}, texto
    campos = {}
    for linha in m.group(1).splitlines():
        if ":" in linha and not linha.startswith(" "):
            k, v = linha.split(":", 1)
            campos[k.strip()] = v.strip()
    return campos, m.group(2)


def ler(p):
    return p.read_text(encoding="utf-8", errors="replace")


def medir(raiz):
    inicio, sob_demanda, itens = 0, 0, {"skills": 0, "comandos": 0, "agentes": 0, "regras": 0}
    for nome in ("CLAUDE.md", ".claude/CLAUDE.md"):
        p = raiz / nome
        if p.exists():
            t = ler(p)
            inicio += len(t)
            for imp in re.findall(r"^@(\S+)", t, re.M):  # import @arquivo no início de uma linha
                q = raiz / imp
                if q.exists():
                    inicio += len(ler(q))
    regras = raiz / ".claude/rules"
    for p in sorted(regras.rglob("*.md")) if regras.exists() else []:
        itens["regras"] += 1
        campos, _ = frontmatter(ler(p))
        if "paths" in campos:
            sob_demanda += len(ler(p))
        else:
            inicio += len(ler(p))
    for pasta, chave, padrao in ((".claude/skills", "skills", "*/SKILL.md"),
                                 (".claude/commands", "comandos", "*.md"),
                                 (".claude/agents", "agentes", "*.md")):
        base = raiz / pasta
        for p in sorted(base.glob(padrao)) if base.exists() else []:
            itens[chave] += 1
            campos, corpo = frontmatter(ler(p))
            inicio += len(campos.get("name", "")) + len(campos.get("description", ""))
            sob_demanda += len(corpo)
    return inicio // 4, sob_demanda // 4, itens


def main():
    if len(sys.argv) < 2:
        print(__doc__.strip())
        return 1
    print(f"{'setup':<28}{'no início':>13}{'sob demanda':>15}   itens")
    for arg in sys.argv[1:]:
        raiz = Path(arg)
        if not raiz.is_dir():
            print(f"{arg}: pasta não existe")
            return 1
        ini, dem, it = medir(raiz)
        nome = raiz.resolve().name
        nome = nome if len(nome) <= 26 else nome[:25] + "…"
        resumo = f"{it['skills']} skills, {it['comandos']} comandos, {it['agentes']} agentes, {it['regras']} regras"
        print(f"{nome:<28}{ini:>9} tok{dem:>11} tok   {resumo}")
    print("tok = caracteres / 4 (estimativa). O número exato da sessão: /context")
    return 0


if __name__ == "__main__":
    sys.exit(main())
