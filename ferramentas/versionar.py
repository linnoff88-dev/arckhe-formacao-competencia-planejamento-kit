#!/usr/bin/env python3
"""versionar.py — guarda a versão atual de um arquivo antes de reescrever.

Uso:  python3 ferramentas/versionar.py war-games/<slug>/wargame.md
      → copia para war-games/<slug>/versoes/v1.md, v2.md, … (o próximo número livre)
"""
import shutil
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        print(__doc__.strip())
        return 1
    p = Path(sys.argv[1])
    pasta = p.parent / "versoes"
    pasta.mkdir(exist_ok=True)
    n = 1
    while (pasta / f"v{n}{p.suffix}").exists():
        n += 1
    destino = pasta / f"v{n}{p.suffix}"
    shutil.copy2(p, destino)
    print(f"guardado: {destino.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
