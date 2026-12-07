---
paths:
  - "planos/**"
  - "war-games/**"
---

# Comentários no trecho

- `<!-- @voce: … -->` é um pedido da pessoa sobre AQUELE trecho. Mude só o trecho; não reescreva o resto.
- Responda no mesmo comentário, sem apagá-lo: `<!-- @voce: <pedido> | Claude: <o que você mudou> -->`.
- Pedido que você não vai fazer (ou que contradiz uma decisão travada): comece a resposta com as palavras `| Claude: não fiz, porque …` e deixe a decisão para a pessoa.
- Ao regenerar o arquivo inteiro, mantenha todos os comentários no lugar.
- No fim, rode `python3 ferramentas/comentarios.py` e diga quantos ficaram pendentes.
