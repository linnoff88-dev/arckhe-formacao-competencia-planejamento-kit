#!/usr/bin/env python3
"""checar_plano.py — confere a FORMA de um plano gravado pelo /plano (planos/<slug>.md).

Uso:  python3 ferramentas/checar_plano.py planos/<slug>.md

Confere: títulos obrigatórios, suposições com evidência + confiança + "se errada",
consequências de 1ª, 2ª e 3ª ordem, cada fase com Resumo e "Pronto quando" com comando,
e nenhuma sobra de modelo (<…>, TODO). Sai 0 e imprime "OK: …" quando passa; sai 1 e lista
o que falta quando não passa. É checagem de forma: se o plano é BOM, quem julga é você.
"""
import re
import sys
from pathlib import Path

TITULOS = ["## TL;DR", "## Perguntas em aberto", "## Suposições", "## Decisões travadas",
           "## Consequências", "## Fases", "## Portão"]


def secao(texto, titulo):
    m = re.search(rf"^{re.escape(titulo)}\s*$(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return m.group(1) if m else ""


def checar(texto):
    erros = []
    if not re.search(r"^# Plano: \S", texto, re.M):
        erros.append("falta o título '# Plano: <nome>'")
    for t in TITULOS:
        if not re.search(rf"^{re.escape(t)}\s*$", texto, re.M):
            erros.append(f"falta a seção '{t}'")
    sup = [l for l in secao(texto, "## Suposições").splitlines() if re.match(r"- S\d+", l)]
    if not sup:
        erros.append("nenhuma suposição S1, S2…")
    for l in sup:
        n = l.split("·")[0].strip("- ").strip()
        for campo in ("evidência:", "confiança:", "se errada:"):
            if campo not in l:
                erros.append(f"{n} sem '{campo}'")
    dec = [l for l in secao(texto, "## Decisões travadas").splitlines() if re.match(r"- D\d+", l)]
    cons = secao(texto, "## Consequências")
    for ordem in ("1ª ordem:", "2ª ordem:", "3ª ordem:"):
        if ordem not in cons:
            erros.append(f"consequências sem '{ordem}'")
    fases = re.split(r"^### ", secao(texto, "## Fases"), flags=re.M)[1:]
    if not fases:
        erros.append("nenhuma fase '### Fase 1 — …'")
    for f in fases:
        nome = f.splitlines()[0].strip()
        if "- Resumo:" not in f:
            erros.append(f"{nome}: falta '- Resumo:'")
        if not re.search(r"- Pronto quando: `[^`]+`", f):
            erros.append(f"{nome}: falta '- Pronto quando: `comando` → resultado'")
    if re.search(r"<[a-zà-ú][^<>\n]*>", texto) or re.search(r"\bTODO\b", texto):
        erros.append("sobrou marcador de modelo (<…> ou TODO)")
    return erros, len(sup), len(dec), len(fases)


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 1
    p = Path(sys.argv[1])
    if not p.exists():
        print(f"não achei {p}")
        return 1
    erros, s, d, f = checar(p.read_text(encoding="utf-8"))
    if erros:
        print(f"FALTA em {p}:")
        for e in erros:
            print(f"  - {e}")
        return 1
    print(f"OK: {s} suposições com evidência, {d} decisões travadas, {f} fases com 'pronto quando', consequências 1ª/2ª/3ª")
    return 0


if __name__ == "__main__":
    sys.exit(main())
