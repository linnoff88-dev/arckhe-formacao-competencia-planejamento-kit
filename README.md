# Kit Planejar antes de construir

![ARCKHÉ AI](capa/capa.png)


Kit do curso **Planejar antes de construir** (Formação Competência com Agentes · curso 3 de 15, ARCKHÉ AI, aberto e gratuito).
Tudo em Python puro (só a biblioteca padrão), para usar com o Claude Code da sua assinatura. Nenhuma chave de API.

Cada aula é uma tag: `git checkout -f aula3 && git clean -fdq` deixa a pasta como ela está na aula 3 (e apaga o que sobrou das aulas anteriores; faça o seu projeto em outra pasta).

| tag | o que entra |
|---|---|
| aula1 | `ferramentas/medir.py` (quanto um setup pesa no contexto), `exemplos/framework-pesado/` e `exemplos/vanilla/`, `prompts/minerar.md`, o projeto de exemplo `exemplos/oficina/` |
| aula2 | skill `/plano` (`.claude/skills/plano/`), `ferramentas/checar_plano.py`, `ferramentas/aprovar.py`, planos de exemplo |
| aula3 | `ferramentas/plano_html.py` (o plano vira página com abas) |
| aula4 | ganchos `ferramentas/ganchos/portao.py` (nada de código antes do OK) e `arquivar.py` (cópia datada de cada plano), ligados em `.claude/settings.json` |
| aula5 | skill `/wargame`, `ferramentas/checar_wargame.py`, `ferramentas/versionar.py`, war games de exemplo |
| aula6 | `prompts/executar.md` (o executor que começa a frio) |
| aula7 | regra `.claude/rules/comentarios.md` e `ferramentas/comentarios.py` (feedback no trecho) |
| aula8 | skills `/handoff` e `/prime`, `ferramentas/handoff.py`, `AGENTS.md` + `CLAUDE.md`, `ferramentas/espelhar_skills.py` (Codex), `prompts/migrar.md`, `testes/` |
| aula9 | `ferramentas/mala.py` (confere tudo o que o git levaria, pelo nome e pelo conteúdo, para nenhum segredo ir junto) |

## Começar

```bash
cd ~ && git clone https://github.com/linnoff88-dev/arckhe-formacao-competencia-planejamento-kit
cd formacao-competencia-planejamento-kit && python3 testes/rodar.py
```

## O processo, do início ao fim

1. 🧠 Medir o que o seu setup carrega e minerar um framework sem instalar: `python3 ferramentas/medir.py .` e o pedido de `prompts/minerar.md`.
2. 🧠 Planejar: `/plano <o que você quer>` no Claude Code → `planos/<slug>.md`.
3. ⚙️ Conferir a forma do plano: `python3 ferramentas/checar_plano.py planos/<slug>.md`.
4. ⚙️ Ler o plano como página: `python3 ferramentas/plano_html.py planos/<slug>.md` → `planos/<slug>.html`.
5. 🧠 Dar o OK (é você quem roda): `python3 ferramentas/aprovar.py planos/<slug>.md`. O gancho `portao.py` bloqueia código antes disso; o `arquivar.py` guarda cada versão do plano em `planos/arquivo/`.
6. 🧠 Trabalho arriscado: `/wargame <tarefa>` com o modelo mais forte e esforço alto → `war-games/<slug>/wargame.md`; conferir com `ferramentas/checar_wargame.py`.
7. 🤖 Executar a frio numa sessão nova, com modelo mais barato: `claude -p "$(cat prompts/executar.md)" --model haiku --effort low --permission-mode acceptEdits --allowedTools "Bash(cd:*)" "Bash(python3 testes_inscricoes.py)"`.
8. 🧠 Comentar no trecho (`<!-- @voce: … -->`) e conferir as respostas: `python3 ferramentas/comentarios.py`.
9. 🧠 Fechar a sessão com `/handoff <assunto>` e abrir a próxima com `/prime`.
10. ⚙️ Levar as skills para o Codex: `python3 ferramentas/espelhar_skills.py`.
11. ⚙️ Levar para outra máquina: `python3 ferramentas/mala.py` → `OK:` (olha tudo o que o git levaria, pelo nome e pelo conteúdo), `git status` para ler o que vai, depois `git push` para um repositório privado seu (ou `git clone voce@outra-maquina:…` pela Tailscale) e `/prime` lá.
12. ⚙️ Testes do kit, sem modelo: `python3 testes/rodar.py` → `OK: 23 testes`.