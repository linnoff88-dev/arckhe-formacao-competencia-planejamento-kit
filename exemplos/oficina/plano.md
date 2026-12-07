# Plano: inscrições da oficina de sábado

Pedido: um jeito simples de inscrever na oficina de bicicleta, com lista de espera.
Detalhe do pedido: baixo

## TL;DR
Um módulo Python pequeno (inscricoes.py) que inscreve, recusa repetido e manda para a espera quando lota.
Cancelar promove o primeiro da espera. Depois grava em arquivo e imprime a lista do sábado.
Nada de site nem login nesta versão: quem usa é a pessoa da associação, no terminal.

## Perguntas em aberto
- Quem avisa a pessoa promovida da espera? (a confirmar: a associação avisa à mão; o programa só mostra quem foi promovido)

## Suposições
- S1 · São 12 vagas por oficina · evidência: README.md, linha 3 · confiança: alta · se errada: muda só o número padrão em nova_turma
- S2 · O e-mail identifica a pessoa (maiúscula e espaço não contam) · evidência: testes_inscricoes.py, linha 25 · confiança: alta · se errada: a mesma pessoa entra duas vezes
- S3 · Quem opera é uma pessoa da associação no terminal, não o público · evidência: pedido · confiança: média · se errada: precisa de formulário e proteção contra robô (outra fase)
- S4 · Uma turma por mês, sem misturar meses · evidência: README.md, linha 3 · confiança: média · se errada: a espera de um mês vaza para o outro

## Decisões travadas
- D1 · Python puro, sem biblioteca externa (os testes já são assim)
- D2 · Cancelar promove sempre o primeiro da espera, na ordem de chegada

## Consequências
- 1ª ordem: inscrever e ver quem está confirmado
- 2ª ordem: lista de espera, cancelamento que libera vaga, recusa de e-mail repetido ou inválido
- 3ª ordem: turma nova a cada mês, a lista guarda dado pessoal (apagar depois da oficina), faltas de quem confirmou

## Fases
### Fase 1 — regras em memória
- Resumo: inscrever, recusar, esperar e cancelar, sem gravar nada
- Passos: criar nova_turma(vagas), inscrever(turma, nome, email) e cancelar(turma, email)
- Arquivos: exemplos/oficina/inscricoes.py
- Pronto quando: `cd exemplos/oficina && python3 testes_inscricoes.py` → OK: 6 testes

### Fase 2 — gravar em arquivo
- Resumo: a turma sobrevive a fechar o terminal
- Passos: salvar(turma, caminho) e carregar(caminho) em JSON; um arquivo por mês (turma-AAAA-MM.json)
- Arquivos: exemplos/oficina/inscricoes.py
- Pronto quando: `python3 -c "import inscricoes"` → sem erro, e salvar seguido de carregar devolve a mesma turma

### Fase 3 — lista do sábado
- Resumo: imprimir confirmados e espera, e apagar os e-mails depois da oficina
- Passos: comando lista (confirmados numerados, depois a espera) e comando apagar-mes
- Arquivos: exemplos/oficina/inscricoes.py
- Pronto quando: `python3 inscricoes.py lista turma-2027-01.json` → confirmados e espera separados

## Portão
O OK fica em planos/APROVADO: quem aprova roda python3 ferramentas/aprovar.py planos/oficina.md
