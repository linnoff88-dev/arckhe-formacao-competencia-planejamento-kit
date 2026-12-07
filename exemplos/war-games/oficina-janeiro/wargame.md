# War game: inscrições da oficina de janeiro no programa novo

## Preâmbulo
A associação do bairro faz uma oficina gratuita de conserto de bicicleta num sábado por mês, com 12 vagas.
Até hoje as inscrições ficavam num caderno. A meta: a oficina de janeiro já roda com o programa
exemplos/oficina/inscricoes.py (fase 1 do plano pronta e testada). Você começa daqui, sem outra conversa.

## Caminho crítico
Fase 1 pronta (testes passando) → digitar as inscrições do caderno → conferir com a pessoa da associação → imprimir a lista na sexta.
Se a digitação atrasar, a sexta atrasa: comece por ela assim que a fase 1 passar.

## Antes da fase 1
- Python 3 instalado (python3 --version responde)
- Foto ou cópia do caderno com as inscrições de janeiro
- Um contato da associação para tirar dúvida de nome ou e-mail ilegível

## Fases
### Fase 1 — regras do programa
- Passos: escrever inscricoes.py seguindo o plano; rodar os testes
- Otimista: os 6 testes passam na primeira rodada
- Pessimista 1: o teste de e-mail repetido falha com "ANA@exemplo.org " → resposta: normalizar o e-mail (minúsculas, sem espaço nas pontas) antes de comparar
- Pessimista 2: o python3 da máquina é antigo e não aceita alguma sintaxe → resposta: usar só o básico (sem match/case, sem tipos novos) e rodar de novo
- Saída: `cd exemplos/oficina && python3 testes_inscricoes.py` → OK: 6 testes

### Fase 2 — passar o caderno para o programa
- Passos: digitar cada inscrição na ordem de chegada do caderno; quem passar das 12 vai para a espera
- Otimista: 15 inscrições legíveis, 12 confirmadas e 3 na espera
- Pessimista 1: e-mail ilegível no caderno → resposta: inscrever com nota "a confirmar" e listar para a associação ligar; não inventar o e-mail
- Pessimista 2: duas pessoas da mesma família com o mesmo e-mail → resposta: parar e perguntar à associação; a regra de duplicado recusaria a segunda
- Pessimista 3: a ordem de chegada não está clara no caderno → resposta: seguir a ordem das páginas e anotar a dúvida no log
- Saída: `python3 inscricoes.py lista turma-2027-01.json` → 12 confirmados e a espera, na ordem do caderno

### Fase 3 — conferir e imprimir
- Passos: mandar a lista para a associação conferir; imprimir na sexta
- Otimista: a associação confere e responde no mesmo dia
- Pessimista 1: a associação só responde no sábado → resposta: imprimir a lista com as dúvidas marcadas e levar o caderno junto
- Pessimista 2: alguém cancela na sexta à noite → resposta: rodar o cancelamento, que promove o primeiro da espera, e imprimir de novo
- Saída: `python3 inscricoes.py lista turma-2027-01.json` → a lista impressa bate com a que a associação conferiu
