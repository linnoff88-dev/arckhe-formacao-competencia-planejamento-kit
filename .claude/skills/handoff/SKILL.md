---
name: handoff
description: Grava a passagem de turno antes de fechar a sessão ou trocar de ferramenta - objetivo, feito, decisões, falta, próxima ação, arquivos e o que não fazer - em handoffs/, com handoffs/latest.md apontando para o mais novo. Use quando pedirem "/handoff", "vou fechar", "passa o turno".
argument-hint: "<assunto em poucas palavras>"
---

# /handoff — passagem de turno

1. Rode `python3 ferramentas/handoff.py novo $ARGUMENTS`. Ele cria o arquivo com as seções vazias e atualiza `handoffs/latest.md`.
2. Preencha cada seção a partir DESTA conversa (não invente, não audite o disco inteiro):
   - **Objetivo**: o que a pessoa quer, numa frase.
   - **Feito**: o que ficou pronto, com a prova (comando e resultado que você viu rodar).
   - **Decisões**: as decisões travadas e o porquê.
   - **Falta**: o que ficou pela metade.
   - **Próxima ação**: UMA ação exata, com o comando, se houver.
   - **Arquivos**: os caminhos que importam, entre crases (`planos/x.md`).
   - **Não fazer**: o que a pessoa proibiu ou ainda não autorizou (publicar, apagar, gastar).
3. Nada de segredo: senha, chave, token, e-mail ou telefone de terceiros não entram.
4. Rode `python3 ferramentas/handoff.py conferir` e corrija até sair `OK`.
5. Responda só: "Handoff em <arquivo>. Na próxima sessão: /prime".
