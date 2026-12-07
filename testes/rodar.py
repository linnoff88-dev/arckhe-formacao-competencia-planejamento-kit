#!/usr/bin/env python3
"""Testes do kit, sem modelo nenhum: python3 testes/rodar.py  → "OK: N testes" e sai 0.
Roda cada ferramenta numa cópia temporária do kit (não suja a sua pasta)."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
n = 0


def roda(cmd, cwd, entrada=None, env=None):
    return subprocess.run(cmd, cwd=cwd, input=entrada, capture_output=True, text=True, env=env, shell=True)


def confere(nome, cond, detalhe=""):
    global n
    if not cond:
        print(f"FALHOU: {nome} {detalhe}")
        sys.exit(1)
    n += 1


def gancho(t, script, alvo):
    dados = json.dumps({"tool_name": "Write", "cwd": str(t), "tool_input": {"file_path": str(t / alvo)}})
    return roda(f"python3 ferramentas/ganchos/{script}", t, dados, env={"PATH": "/usr/bin:/bin", "CLAUDE_PROJECT_DIR": str(t)})


with tempfile.TemporaryDirectory() as d:
    t = Path(d) / "kit"
    shutil.copytree(KIT, t, ignore=shutil.ignore_patterns(".git", "__pycache__", "planos", "handoffs", ".agents", "versoes", "conversa.jsonl"))
    r = roda("python3 ferramentas/medir.py exemplos/framework-pesado exemplos/vanilla", t)
    confere("medir", r.returncode == 0 and "36 comandos" in r.stdout, r.stdout)
    confere("plano bom passa", roda("python3 ferramentas/checar_plano.py exemplos/oficina/plano.md", t).returncode == 0)
    r = roda("python3 ferramentas/checar_plano.py exemplos/oficina/plano-furado.md", t)
    confere("plano furado falha", r.returncode == 1 and "S2 sem 'evidência:'" in r.stdout, r.stdout)
    (t / "planos").mkdir()
    shutil.copy(t / "exemplos/oficina/plano.md", t / "planos/oficina.md")
    r = roda("python3 ferramentas/plano_html.py planos/oficina.md", t)
    confere("html", r.returncode == 0 and "6 abas · 3 fases" in r.stdout and (t / "planos/oficina.html").exists(), r.stdout)
    confere("portão livre em planos/", gancho(t, "portao.py", "planos/x.md").returncode == 0)
    r = gancho(t, "portao.py", "planos/APROVADO")
    confere("agente não grava o OK", r.returncode == 2 and "o OK é da pessoa" in r.stderr, r.stderr)
    r = gancho(t, "portao.py", "exemplos/oficina/inscricoes.py")
    confere("portão fecha sem OK", r.returncode == 2 and "nenhum plano aprovado" in r.stderr, r.stderr)
    roda("python3 ferramentas/aprovar.py planos/oficina.md", t)
    confere("portão abre com OK", gancho(t, "portao.py", "exemplos/oficina/inscricoes.py").returncode == 0)
    r = roda("python3 ferramentas/plano_html.py planos/oficina.md", t)
    confere("página: aprovado", "portão aprovado" in r.stdout, r.stdout)
    md = t / "planos/oficina.md"
    original = md.read_text(encoding="utf-8")
    md.write_text(original.replace("- 3ª ordem:", "- 3ª ordem: oficina adiada pela chuva\n- 3ª ordem:", 1), encoding="utf-8")
    r = roda("python3 ferramentas/plano_html.py planos/oficina.md", t)
    pagina = (t / "planos/oficina.html").read_text(encoding="utf-8")
    confere("página: plano mudou fecha o estado", "portão fechado: o plano mudou depois do OK" in r.stdout, r.stdout)
    confere("página: todas as linhas da 3ª ordem", "oficina adiada pela chuva" in pagina and "turma nova a cada mês" in pagina)
    md.write_text(original, encoding="utf-8")
    with open(t / "planos/oficina.md", "a", encoding="utf-8") as f:
        f.write("\n- mudança depois do OK\n")
    r = gancho(t, "portao.py", "exemplos/oficina/inscricoes.py")
    confere("portão fecha se o plano mudou", r.returncode == 2 and "mudou depois do OK" in r.stderr, r.stderr)
    r = gancho(t, "arquivar.py", "planos/oficina.md")
    confere("arquiva", r.returncode == 0 and len(list((t / "planos/arquivo").glob("*-oficina.md"))) == 1, r.stdout)
    confere("não arquiva código", gancho(t, "arquivar.py", "exemplos/oficina/README.md").stdout == "")
    confere("wargame bom", roda("python3 ferramentas/checar_wargame.py exemplos/war-games/oficina-janeiro/wargame.md", t).returncode == 0)
    confere("wargame céu azul", roda("python3 ferramentas/checar_wargame.py exemplos/war-games/ceu-azul/wargame.md", t).returncode == 1)
    r = roda("python3 ferramentas/versionar.py exemplos/war-games/oficina-janeiro/wargame.md", t)
    confere("versão", "versoes/v1.md" in r.stdout, r.stdout)
    (t / "planos/oficina.md").write_text("x <!-- @voce: troque 12 por 10 -->\ny <!-- @voce: ok? | Claude: sim -->\n", encoding="utf-8")
    r = roda("python3 ferramentas/comentarios.py planos", t)
    confere("comentários", r.returncode == 1 and "Pendentes: 1" in r.stdout and "Resolvidos: 1" in r.stdout, r.stdout)
    r = roda("python3 ferramentas/handoff.py novo teste do kit && python3 ferramentas/handoff.py conferir", t)
    confere("handoff vazio reprova", r.returncode == 1 and "seção 'Objetivo' vazia" in r.stdout, r.stdout)
    r = roda("python3 ferramentas/espelhar_skills.py && python3 ferramentas/espelhar_skills.py --conferir", t)
    confere("espelhar", r.returncode == 0 and "OK: 4 skills" in r.stdout, r.stdout)
    if (t / "ferramentas/mala.py").exists():  # aula 9
        roda("git init -q", t)
        (t / "planos/senha-wifi.txt").write_text("1234", encoding="utf-8")
        r = roda("python3 ferramentas/mala.py", t)
        confere("mala barra segredo pelo nome", r.returncode == 1 and "senha-wifi.txt: nome" in r.stdout, r.stdout)
        (t / "planos/senha-wifi.txt").unlink()
        r = roda("python3 ferramentas/mala.py", t)
        confere("mala ok", r.returncode == 0 and "nenhum segredo" in r.stdout, r.stdout)
        # o cenário da revisão: projeto sem .env no .gitignore, token num .md da raiz, chave dentro do plano
        (t / ".gitignore").write_text("__pycache__/\n", encoding="utf-8")
        (t / ".env").write_text("CHAVE" + "_API=abc123\n", encoding="utf-8")
        (t / "notas-acesso.md").write_text("painel da associação\n" + "tok" + "en: " + "gh" + "p_" + "a" * 36 + "\n", encoding="utf-8")
        plano = (t / "planos/oficina.md").read_text(encoding="utf-8")
        (t / "planos/oficina.md").write_text(plano + "\n" + "api" + "_key = " + "sk" + "-" + "b" * 24 + "\n", encoding="utf-8")
        r = roda("python3 ferramentas/mala.py", t)
        confere("mala: cenário da revisão", r.returncode == 1 and "FALHOU: .env: nome" in r.stdout
                and "FALHOU: notas-acesso.md:2" in r.stdout and "FALHOU: planos/oficina.md:" in r.stdout, r.stdout)
print(f"OK: {n} testes")
