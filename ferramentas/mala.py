#!/usr/bin/env python3
"""A mala para a outra máquina: confere TUDO o que o git levaria, antes do push.

    python3 ferramentas/mala.py        → "OK: N arquivos prontos para a outra máquina" e sai 0
                                         (ou "FALHOU: …" e sai 1 se achar segredo)

Olha todo arquivo que o git levaria: os já versionados (git ls-files) e os novos que o .gitignore
não esconde (git ls-files --others --exclude-standard). Barra:
  - pelo nome: .env, chaves (.pem, .key, id_rsa), credenciais, settings.local.json, nomes com senha/token/secret;
  - pelo conteúdo: linhas como "senha: …", "token = …", "api_key: …", chaves privadas e prefixos de token conhecidos.
Não viaja de jeito nenhum: o login do Claude Code e o ~/.claude de cada máquina.
É uma rede de segurança, não uma garantia: rode também `git status` e leia o que vai antes do push.
"""
import fnmatch
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path.cwd()
NOME = [".env", ".env.*", "*.pem", "*.key", "id_rsa*", "id_ed25519*", "credentials*", "*credenciais*",
        "settings.local.json", "*senha*", "*password*", "*token*", "*secret*"]
CONTEUDO = [
    re.compile(r"(?i)\b(senha|password|passwd|token|api[_-]?key|secret|chave)\b\s*[:=]\s*['\"]?[^\s'\"]{6,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\b(sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|xox[abp]-[A-Za-z0-9-]{10,})"),
]


def git(*args):
    r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"FALHOU: git {' '.join(args)}: {r.stderr.strip() or 'esta pasta não é um repositório git'}")
        sys.exit(1)
    return [l for l in r.stdout.splitlines() if l]


arquivos = sorted(set(git("ls-files") + git("ls-files", "--others", "--exclude-standard")))
achados, grupos = [], {}
for rel in arquivos:
    p = RAIZ / rel
    if not p.is_file():
        continue
    grupos[Path(rel).parts[0]] = grupos.get(Path(rel).parts[0], 0) + 1
    if any(fnmatch.fnmatch(p.name.lower(), n) for n in NOME):
        achados.append(f"{rel}: nome de arquivo de segredo")
        continue
    if p.stat().st_size > 1_000_000:
        continue
    try:
        texto = p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    for n, linha in enumerate(texto.splitlines(), 1):
        if any(c.search(linha) for c in CONTEUDO):
            achados.append(f"{rel}:{n}: parece senha, chave ou token")
            break

print("vai: " + ", ".join(f"{g} ({n})" for g, n in sorted(grupos.items())))
print("fica: o login do Claude Code e o ~/.claude de cada máquina")
if achados:
    for a in achados:
        print(f"FALHOU: {a}")
    print("Tire do projeto, ponha no .gitignore ou troque o valor por um lugar fora do git. Depois rode de novo.")
    sys.exit(1)
print(f"OK: {len(arquivos)} arquivos prontos para a outra máquina, nenhum segredo à vista (confira também o git status)")
