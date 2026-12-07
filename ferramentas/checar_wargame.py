#!/usr/bin/env python3
"""checar_wargame.py — confere a FORMA de um war game (war-games/<slug>/wargame.md).

Uso:  python3 ferramentas/checar_wargame.py war-games/<slug>/wargame.md

Confere: preâmbulo, caminho crítico, "Antes da fase 1", e em CADA fase: passos, um cenário
otimista, pelo menos dois pessimistas, cada um com "→ resposta:", e uma saída com comando.
Sai 0 com "OK: …"; sai 1 listando o que falta. Se os cenários são realistas, quem julga é você.
"""
import re
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 1
    p = Path(sys.argv[1])
    if not p.exists():
        print(f"não achei {p}")
        return 1
    texto = p.read_text(encoding="utf-8")
    erros = []
    for t in ("## Preâmbulo", "## Caminho crítico", "## Antes da fase 1", "## Fases"):
        if not re.search(rf"^{t}\s*$", texto, re.M):
            erros.append(f"falta a seção '{t}'")
    fases = re.split(r"^### ", texto.split("## Fases", 1)[-1], flags=re.M)[1:]
    if not fases:
        erros.append("nenhuma fase '### Fase 1 — …'")
    pess_total = 0
    for f in fases:
        nome = f.splitlines()[0].strip()
        if "- Passos:" not in f:
            erros.append(f"{nome}: falta '- Passos:'")
        if "- Otimista:" not in f:
            erros.append(f"{nome}: falta o cenário otimista")
        pess = re.findall(r"^- Pessimista \d+: (.+)$", f, re.M)
        if len(pess) < 2:
            erros.append(f"{nome}: {len(pess)} pessimista(s), precisa de 2 ou mais")
        for i, linha in enumerate(pess, 1):
            if "→ resposta:" not in linha:
                erros.append(f"{nome}: pessimista {i} sem '→ resposta:'")
        pess_total += len(pess)
        if not re.search(r"^- Saída: `[^`]+`", f, re.M):
            erros.append(f"{nome}: falta '- Saída: `comando` → resultado'")
    if erros:
        print(f"FALTA em {p}:")
        for e in erros:
            print(f"  - {e}")
        return 1
    print(f"OK: {len(fases)} fases, {pess_total} cenários pessimistas com resposta, saída com comando em todas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
