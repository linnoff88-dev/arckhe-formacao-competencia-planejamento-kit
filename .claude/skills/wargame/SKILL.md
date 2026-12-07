---
name: wargame
description: Simula a execução de um plano ANTES de executar - caminho crítico, suposições e, por fase, o cenário otimista e os pessimistas com resposta e critério de saída. Grava war-games/<slug>/wargame.md para outro agente (mais barato) executar a frio. Use com o modelo mais forte e esforço alto, quando pedirem "/wargame" ou "simula o que pode dar errado".
argument-hint: "<o plano ou a tarefa a simular>"
---

# /wargame — o modelo forte pensa, o executor faz

Tarefa: $ARGUMENTS

Você NÃO executa nada. Você imagina a execução, fase por fase, supondo que vai bater em barreira, por mais capaz que seja. Quem vai executar é outro agente, talvez menos capaz, começando a frio: sem esta conversa, só com o arquivo.

## Como pensar

1. Se existe plano (`planos/*.md`), parta dele. Leia o código e o ambiente antes de supor (versões, pastas, o que já existe).
2. Ache o **caminho crítico**: a sequência que, se atrasar, atrasa tudo.
3. Para cada fase: o cenário otimista (tudo certo de primeira) e **pelo menos dois pessimistas** (o que realmente costuma dar errado aqui), cada um com a resposta: o que o executor faz quando acontecer.
4. Critério de saída por fase: um comando e o resultado que prova que a fase acabou. O executor só passa de fase quando o critério bate.
5. Escreva para quem não estava aqui: frases curtas, sem "como combinamos", sem atalho de contexto.

## Versões

Antes de reescrever um wargame que já existe, guarde a versão atual: `python3 ferramentas/versionar.py war-games/<slug>/wargame.md`. Um laço de "melhore isso" sem versão pode estragar o que estava bom.

## Formato (o `ferramentas/checar_wargame.py` confere)

```
# War game: <título>

## Preâmbulo
<quem pede, o que se constrói, para quem; o executor começa daqui>

## Caminho crítico
<a sequência que não pode atrasar>

## Antes da fase 1
- <o que precisa existir antes: acesso, arquivo, versão>

## Fases
### Fase 1 — <nome>
- Passos: <passos>
- Otimista: <tudo dá certo>
- Pessimista 1: <o que dá errado> → resposta: <o que fazer>
- Pessimista 2: <o que dá errado> → resposta: <o que fazer>
- Saída: `<comando>` → <resultado>
```

Termine rodando `python3 ferramentas/checar_wargame.py war-games/<slug>/wargame.md` e corrija até sair `OK`.
