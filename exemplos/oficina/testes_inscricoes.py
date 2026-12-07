#!/usr/bin/env python3
"""Testes da fase 1 da oficina. Rode na pasta exemplos/oficina:  python3 testes_inscricoes.py
Sai 0 e imprime "OK: 6 testes" quando inscricoes.py faz o que o plano pede."""
import sys

try:
    from inscricoes import inscrever, cancelar, nova_turma
except ImportError as e:
    print(f"FALHOU: ainda não existe inscricoes.py com inscrever, cancelar e nova_turma ({e})")
    sys.exit(1)

testes = 0


def confere(nome, obtido, esperado):
    global testes
    if obtido != esperado:
        print(f"FALHOU: {nome}: esperava {esperado!r}, veio {obtido!r}")
        sys.exit(1)
    testes += 1


t = nova_turma(vagas=2)
confere("1ª inscrição confirma", inscrever(t, "Ana", "ana@exemplo.org"), "confirmado")
confere("e-mail repetido é recusado", inscrever(t, "Ana", "ANA@exemplo.org "), "duplicado")
confere("e-mail sem @ é inválido", inscrever(t, "Bia", "bia.exemplo.org"), "invalido")
inscrever(t, "Caio", "caio@exemplo.org")
confere("turma cheia vai para a espera", inscrever(t, "Davi", "davi@exemplo.org"), "espera")
confere("cancelar promove o 1º da espera", cancelar(t, "ana@exemplo.org"), "davi@exemplo.org")
confere("cancelar quem não está inscrito", cancelar(t, "ninguem@exemplo.org"), None)
print(f"OK: {testes} testes")
