# Kit Planejar antes de construir

Núcleo que vale para qualquer agente (Claude Code, Codex, outro).

- Antes de construir: plano em `planos/<slug>.md` (formato da skill plano) e o OK da pessoa (`planos/APROVADO`).
- Plano aprovado não muda em silêncio: mudou, pede OK de novo.
- Trabalho arriscado ou longo: war game em `war-games/<slug>/wargame.md` antes de executar.
- Comentários `<!-- @voce: … -->` são pedidos sobre aquele trecho: responda no próprio comentário.
- Ao parar: handoff em `handoffs/` (`python3 ferramentas/handoff.py novo <assunto>`). Ao voltar: ler `handoffs/latest.md`.
- Nunca publicar, apagar ou gastar crédito sem a pessoa pedir.
