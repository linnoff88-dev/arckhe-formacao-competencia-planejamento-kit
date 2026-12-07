#!/usr/bin/env python3
"""aprovar.py — o SEU OK no plano. Abre o portão para o agente escrever código.

Uso:  python3 ferramentas/aprovar.py planos/<slug>.md

Primeiro roda o checar_plano.py (plano furado não se aprova). Depois grava planos/APROVADO com o
caminho do plano e a impressão digital (sha256) dele. Se o plano mudar depois do OK, a impressão
não bate e o portão fecha de novo: decisão travada só muda com OK novo.
Quem roda este comando é você, não o agente.
"""
import hashlib
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 1
    plano = Path(sys.argv[1])
    aqui = Path(__file__).parent
    r = subprocess.run([sys.executable, str(aqui / "checar_plano.py"), str(plano)], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout.strip())
        print("Não aprovado: conserte o plano e rode de novo.")
        return 1
    sha = hashlib.sha256(plano.read_bytes()).hexdigest()
    (plano.parent / "APROVADO").write_text(
        f"plano: {plano.as_posix()}\nsha256: {sha}\nem: {datetime.now():%Y-%m-%d %H:%M}\n", encoding="utf-8")
    print(f"Aprovado: {plano.as_posix()} (sha256 {sha[:12]}…). O portão está aberto para este plano.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
