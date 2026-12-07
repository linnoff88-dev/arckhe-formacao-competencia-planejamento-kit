#!/usr/bin/env python3
"""espelhar_skills.py — as mesmas skills no Claude Code e no Codex.

Uso:
  python3 ferramentas/espelhar_skills.py             copia .claude/skills/<nome>/ para .agents/skills/<nome>/
  python3 ferramentas/espelhar_skills.py --conferir  só diz o que está diferente (sai 1 se houver)

O Claude Code lê skills de .claude/skills/; o Codex, de .agents/skills/. O arquivo é o mesmo
(SKILL.md com name e description no topo); só muda a pasta. A fonte da verdade fica em .claude/skills/.
"""
import filecmp
import re
import shutil
import sys
from pathlib import Path

ORIGEM, DESTINO = Path(".claude/skills"), Path(".agents/skills")


def tem_cabecalho(skill):
    t = (skill / "SKILL.md").read_text(encoding="utf-8")
    return bool(re.search(r"^name: \S", t, re.M) and re.search(r"^description: \S", t, re.M))


def main():
    conferir = "--conferir" in sys.argv
    skills = sorted(p for p in ORIGEM.iterdir() if (p / "SKILL.md").exists()) if ORIGEM.exists() else []
    if not skills:
        print("nenhuma skill em .claude/skills/")
        return 1
    diferentes = []
    for s in skills:
        if not tem_cabecalho(s):
            print(f"{s.name}: SKILL.md sem name/description no topo (o Codex exige os dois)")
            return 1
        alvo = DESTINO / s.name
        cmp = filecmp.dircmp(s, alvo) if alvo.exists() else None
        if cmp is None or cmp.left_only or cmp.right_only or cmp.diff_files:
            diferentes.append(s.name)
            if not conferir:
                shutil.rmtree(alvo, ignore_errors=True)
                shutil.copytree(s, alvo)
    nomes = ", ".join(s.name for s in skills)
    if conferir:
        if diferentes:
            print(f"diferentes em .agents/skills: {', '.join(diferentes)} (rode sem --conferir)")
            return 1
        print(f"OK: {len(skills)} skills iguais nas duas pastas ({nomes})")
        return 0
    print(f"copiadas {len(diferentes)} de {len(skills)} skills para .agents/skills ({nomes})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
