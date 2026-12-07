#!/usr/bin/env python3
"""comentarios.py — os seus comentários no trecho certo do plano, e o que o Claude respondeu.

Uso:  python3 ferramentas/comentarios.py [arquivo ou pasta ...]     (padrão: planos/ e war-games/)

Você comenta DENTRO do arquivo, colado no trecho:   <!-- @voce: troque 12 por 10 vagas -->
O Claude corrige só aquele trecho e responde no mesmo comentário, sem apagá-lo:
                                                    <!-- @voce: troque 12 por 10 vagas | Claude: troquei em S1 e na fase 1 -->
O script lista os pendentes (com arquivo e linha) e os resolvidos. Sai 1 enquanto houver pendente.
"""
import re
import sys
from pathlib import Path

PADRAO = re.compile(r"<!-- @voce: (.*?) -->")


def arquivos(alvos):
    for a in alvos:
        p = Path(a)
        if p.is_dir():
            yield from sorted(x for x in p.rglob("*") if x.suffix in (".md", ".html") and "arquivo" not in x.parts
                              and "versoes" not in x.parts)
        elif p.is_file():
            yield p


def main():
    alvos = sys.argv[1:] or ["planos", "war-games"]
    pendentes, resolvidos = [], []
    for p in arquivos(alvos):
        for n, linha in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for m in PADRAO.finditer(linha):
                texto = m.group(1)
                if " | Claude: " in texto:
                    pedido, resposta = texto.split(" | Claude: ", 1)
                    resolvidos.append(f"{p.as_posix()}:{n}  {pedido}  →  Claude: {resposta}")
                else:
                    pendentes.append(f"{p.as_posix()}:{n}  {texto}")
    print(f"Pendentes: {len(pendentes)}")
    for x in pendentes:
        print(f"  {x}")
    print(f"Resolvidos: {len(resolvidos)}")
    for x in resolvidos:
        print(f"  {x}")
    return 1 if pendentes else 0


if __name__ == "__main__":
    sys.exit(main())
