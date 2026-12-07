---
name: plano
description: Planeja um trabalho ANTES de construir. Lê o código, pergunta só o que o código não responde, lista suposições com evidência, trava decisões e grava planos/<slug>.md. Não escreve código antes do OK. Use quando pedirem "/plano", "planeja", "faz um plano antes".
argument-hint: "<o que você quer construir>"
---

# /plano — planejar antes de construir

Pedido: $ARGUMENTS

Você só PLANEJA. Nada de código, nada de instalar, nada de criar arquivo fora de `planos/` até a pessoa dizer "aprovado".

## Estágios (pule os que o pedido já responde)

0. **Ler antes de perguntar.** Olhe a pasta (README, arquivos principais, testes). Anote o que o código já responde: não pergunte isso.
1. **Medir o detalhe do pedido.** Baixo (uma frase vaga), médio ou alto (diz telas, dados, regras e como saber que ficou pronto). Detalhe alto: pule para o estágio 3.
2. **Perguntar pouco.** No máximo 4 perguntas por rodada, de preferência de múltipla escolha com uma opção livre; nunca 4 perguntas abertas longas de uma vez. Pergunte primeiro o que muda o plano inteiro (quem usa, o que não pode dar errado, o que fica fora). Pedido simples: uma rodada basta.
   - Sem como perguntar (modo não interativo, `claude -p`): NÃO invente a resposta. Escreva as perguntas em "Perguntas em aberto" e siga com a suposição mais provável, marcada "a confirmar".
3. **Suposições com evidência.** Numere S1, S2… Cada uma diz: a suposição · evidência (arquivo e linha, ou "pedido") · confiança (alta, média, baixa) · se estiver errada (o que quebra).
4. **Decisões travadas.** Numere D1, D2… Só entra o que a pessoa confirmou ou o código prova. Decisão travada não muda sem a pessoa pedir.
5. **Plano.** TL;DR em 3 linhas. Consequências de 1ª, 2ª e 3ª ordem (o que a pessoa pediu; o que isso obriga a existir; o que acontece depois, com o tempo e com o uso). Fases pequenas; cada fase tem um resumo de uma linha, os passos, os arquivos e um "pronto quando" que se confere com um comando.
6. **Portão.** Grave o plano e pare. Diga: "Plano em planos/<slug>.md. Para aprovar: python3 ferramentas/aprovar.py planos/<slug>.md".

## Formato do arquivo (não mude os títulos: o `ferramentas/checar_plano.py` confere)

```
# Plano: <título curto>

Pedido: <o pedido, em uma linha>
Detalhe do pedido: <baixo | médio | alto>

## TL;DR
<3 linhas>

## Perguntas em aberto
- <pergunta> (a confirmar: <a suposição usada>)   ← ou "- nenhuma"

## Suposições
- S1 · <suposição> · evidência: <arquivo:linha ou pedido> · confiança: <alta|média|baixa> · se errada: <o que quebra>

## Decisões travadas
- D1 · <decisão>

## Consequências
- 1ª ordem: <o que foi pedido>
- 2ª ordem: <o que isso obriga a existir>
- 3ª ordem: <o que acontece com o tempo e com o uso>

## Fases
### Fase 1 — <nome>
- Resumo: <uma linha>
- Passos: <passos>
- Arquivos: <arquivos>
- Pronto quando: `<comando>` → <resultado esperado>

## Portão
O OK fica em planos/APROVADO: quem aprova roda python3 ferramentas/aprovar.py planos/<slug>.md
```

Antes de parar, rode `python3 ferramentas/checar_plano.py planos/<slug>.md` e corrija até sair `OK`.
