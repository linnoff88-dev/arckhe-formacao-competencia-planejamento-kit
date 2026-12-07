#!/usr/bin/env python3
"""plano_html.py — transforma o plano (planos/<slug>.md) numa página HTML com abas, para você LER de verdade.

Uso:  python3 ferramentas/plano_html.py planos/<slug>.md      → grava planos/<slug>.html

Abas: Resumo (TL;DR + perguntas), Fases (resumo em negrito no topo de cada fase), Consequências
(1ª, 2ª e 3ª ordem lado a lado), Suposições e decisões, Log (planos/<slug>-log.md, se existir) e Estado
(o portão: aguardando OK, aprovado, ou fechado se o plano mudou depois do OK). Comentários <!-- @voce: … --> aparecem como nota amarela.
Não chama modelo nenhum: o mesmo .md dá sempre o mesmo .html.
"""
import hashlib
import html
import re
import sys
from pathlib import Path

CSS = """body{font:16px/1.5 system-ui,sans-serif;margin:0;background:#f6f4ef;color:#1d1a16}
header{padding:20px 24px;background:#1c1c1f;color:#f3efe7}header h1{margin:0;font-size:22px}
header p{margin:6px 0 0;color:#cfc9bd}nav{display:flex;flex-wrap:wrap;gap:6px;padding:10px 24px;background:#e9e3d6}
nav button{border:0;border-radius:6px;padding:8px 12px;background:#fff;cursor:pointer;font:inherit}
nav button.on{background:#E9B949;font-weight:600}section{display:none;padding:18px 24px;max-width:960px}
section.on{display:block}.fase{background:#fff;border-left:4px solid #E9B949;padding:10px 14px;margin:10px 0}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}
.cols div{background:#fff;padding:10px 14px;border-top:3px solid #55555f}mark{background:#FEF9C3;padding:2px 4px}
code{background:#eee;padding:1px 4px;border-radius:4px}.estado{font-size:20px;font-weight:600}"""
JS = """document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{
document.querySelectorAll('nav button,section').forEach(x=>x.classList.remove('on'));
b.classList.add('on');document.getElementById(b.dataset.aba).classList.add('on')});"""


def secao(texto, titulo):
    m = re.search(rf"^## {re.escape(titulo)}\s*$(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return m.group(1).strip() if m else ""


def linha_html(l):
    l = html.escape(l, quote=False)
    l = re.sub(r"&lt;!-- @voce: (.*?) --&gt;", r"<mark>Você: \1</mark>", l)
    l = re.sub(r"`([^`]+)`", r"<code>\1</code>", l)
    return re.sub(r"^- ", "", l)


def lista(bloco):
    itens = [linha_html(l) for l in bloco.splitlines() if l.strip()]
    return "<ul>" + "".join(f"<li>{i}</li>" for i in itens) + "</ul>" if itens else "<p>(vazio)</p>"


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 1
    md = Path(sys.argv[1])
    texto = md.read_text(encoding="utf-8")
    titulo = re.search(r"^# Plano: (.+)$", texto, re.M)
    titulo = titulo.group(1).strip() if titulo else md.stem
    pedido = re.search(r"^Pedido: (.+)$", texto, re.M)
    fases = re.split(r"^### ", secao(texto, "Fases"), flags=re.M)[1:]
    fases_html = ""
    for f in fases:
        nome, *resto = f.strip().splitlines()
        resumo = next((l.split(":", 1)[1].strip() for l in resto if l.startswith("- Resumo:")), "")
        outras = "\n".join(l for l in resto if not l.startswith("- Resumo:"))
        fases_html += (f"<div class='fase'><h3>{html.escape(nome)}</h3><p><b>{html.escape(resumo)}</b></p>"
                       f"{lista(outras)}</div>")
    cons = secao(texto, "Consequências")
    ordens = {"1ª ordem": [], "2ª ordem": [], "3ª ordem": []}
    atual = None
    for l in cons.splitlines():  # todas as linhas de cada ordem, não só a primeira
        m = re.match(r"\s*- ([123]ª ordem): (.+)", l)
        if m:
            atual = m.group(1)
            ordens[atual].append(m.group(2).strip())
        elif atual and re.match(r"\s*- (.+)", l):
            ordens[atual].append(re.match(r"\s*- (.+)", l).group(1).strip())
    cols = ""
    for ordem, itens in ordens.items():
        corpo_ordem = "".join(f"<p>{html.escape(i)}</p>" for i in itens) or "<p>(falta)</p>"
        cols += f"<div><h3>{ordem}</h3>{corpo_ordem}</div>"
    log = md.with_name(md.stem + "-log.md")
    log_html = lista(log.read_text(encoding="utf-8")) if log.exists() else "<p>Ainda não executado.</p>"
    aprovado = md.parent / "APROVADO"
    estado = "aguardando OK"
    if aprovado.exists() and f"plano: {md.as_posix()}" in aprovado.read_text(encoding="utf-8"):
        # a mesma conta do portão: o OK só vale se a impressão digital do plano não mudou
        campos = dict(l.split(": ", 1) for l in aprovado.read_text(encoding="utf-8").splitlines() if ": " in l)
        if hashlib.sha256(md.read_bytes()).hexdigest() == campos.get("sha256"):
            estado = "aprovado"
        else:
            estado = "fechado: o plano mudou depois do OK"
    abas = [("resumo", "Resumo", f"<p>{lista(secao(texto, 'TL;DR'))}</p><h3>Perguntas em aberto</h3>"
                                 f"{lista(secao(texto, 'Perguntas em aberto'))}"),
            ("fases", f"Fases ({len(fases)})", fases_html),
            ("cons", "Consequências", f"<div class='cols'>{cols}</div>"),
            ("sup", "Suposições e decisões", f"<h3>Suposições</h3>{lista(secao(texto, 'Suposições'))}"
                                             f"<h3>Decisões travadas</h3>{lista(secao(texto, 'Decisões travadas'))}"),
            ("log", "Log", log_html),
            ("estado", "Estado", f"<p class='estado'>Portão: {estado}</p>")]
    nav = "".join(f"<button data-aba='{i}' class='{'on' if n == 0 else ''}'>{r}</button>"
                  for n, (i, r, _) in enumerate(abas))
    corpo = "".join(f"<section id='{i}' class='{'on' if n == 0 else ''}'>{c}</section>"
                    for n, (i, _, c) in enumerate(abas))
    pagina = (f"<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'><meta name='viewport' "
              f"content='width=device-width,initial-scale=1'><title>Plano: {html.escape(titulo)}</title>"
              f"<style>{CSS}</style></head><body><header><h1>Plano: {html.escape(titulo)}</h1>"
              f"<p>{html.escape(pedido.group(1)) if pedido else ''}</p></header><nav>{nav}</nav>{corpo}"
              f"<script>{JS}</script></body></html>\n")
    saida = md.with_suffix(".html")
    saida.write_text(pagina, encoding="utf-8")
    notas = sum(1 for c in re.findall(r"<!-- @voce: (.*?) -->", texto) if " | Claude: " not in c)
    print(f"{saida}: {len(abas)} abas · {len(fases)} fases · portão {estado} · {notas} comentário(s) pendente(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
