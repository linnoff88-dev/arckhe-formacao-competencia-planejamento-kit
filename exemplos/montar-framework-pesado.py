#!/usr/bin/env python3
"""Monta exemplos/framework-pesado/: um setup FICTÍCIO no jeito dos frameworks grandes
(muitos comandos, muitos agentes, instruções longas). Serve só para o medir.py comparar
com o exemplos/vanilla/. Nenhum texto vem de framework real.

    python3 exemplos/montar-framework-pesado.py
"""
from pathlib import Path

RAIZ = Path(__file__).parent / "framework-pesado"
FASES = ["descobrir", "pesquisar", "requisitos", "arquitetura", "fatiar", "planejar", "executar",
         "revisar", "testar", "documentar", "entregar", "retrospectiva"]
PAPEIS = ["analista", "arquiteto", "pesquisador", "planejador", "executor", "revisor", "testador",
          "documentador", "guardiao-de-escopo", "orquestrador"]
PARAGRAFO = ("Siga o processo completo desta fase antes de passar para a próxima. Registre cada decisão "
             "no arquivo de estado, confira o checklist da fase, atualize o índice de artefatos e só então "
             "chame o próximo papel. Se faltar informação, volte à fase anterior e refaça o artefato. ")


def escreve(caminho, texto):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(texto, encoding="utf-8")


def main():
    escreve(RAIZ / "CLAUDE.md", "# Framework\n\n" + "Leia sempre o manual inteiro antes de agir.\n" * 40
            + "\n" + PARAGRAFO * 30)
    for i, fase in enumerate(FASES):
        for variante in ("", "-rapido", "-completo"):
            nome = f"fw-{fase}{variante}"
            escreve(RAIZ / f".claude/commands/{nome}.md",
                    f"---\ndescription: Fase {i + 1} ({fase}{variante}) do processo do framework: abre o checklist, "
                    f"carrega o estado e chama os papéis certos na ordem certa.\n---\n\n" + PARAGRAFO * 25)
    for papel in PAPEIS:
        escreve(RAIZ / f".claude/agents/{papel}.md",
                f"---\nname: {papel}\ndescription: Papel {papel} do framework. Use sempre que a fase pedir "
                f"o {papel}; ele lê o estado, segue o checklist e entrega o artefato da fase.\n---\n\n" + PARAGRAFO * 60)
    escreve(RAIZ / ".claude/rules/processo.md", "# Processo\n\n" + PARAGRAFO * 20)
    print(f"montado em {RAIZ}")


if __name__ == "__main__":
    main()
