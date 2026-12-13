# LEIA PRIMEIRO · bairros-divinopolis (BDV)

Atualizado em 13/12/2026 (SES-01) · Códigos da NOMENCLATURA v1.0 · Ponto de partida de toda sessão.

## Abertura de sessão

1. **PO:** dá duplo clique em `scripts\sincronizar_pc.cmd` (PC igual ao GitHub) e diz ao Claude: **"abertura pronta"**.
2. **Claude:** lê o repositório (`dev`), este arquivo, o Plano de Atividades e o último resumo, confere `_entrada\` e
   propõe o plano do dia.

**Fechamento:** o Claude atualiza Plano, Índice, Decisões, CHANGELOG e o resumo da sessão, faz commit e push na `dev` e
abre o PR `dev → main`. **O merge do PO publica o app** (GitHub Pages). Depois o PO roda o `sincronizar_pc.cmd`.

## Onde está a verdade do projeto

| Onde | Endereço |
| --- | --- |
| App publicado | https://jmariahprt.github.io/bairros-divinopolis/ (branch `main`) |
| GitHub (público) | `github.com/jmariahprt/bairros-divinopolis` · `dev` (trabalho) e `main` (publicado) |
| PC do fundador | `G:\!jmariah_2k26\divinopolis\mapa` |
| Como o app funciona | `docs/04_tecnico/BairrosDiv_Documentacao_Tecnica_v1.1.md` |
| Atividades | `docs/05_cronograma/BairrosDiv_Plano_de_Atividades_v1.0.md` |

## Regras principais

- **Nada vai para a `main` sem o merge do PO** (DEC-02): o merge é a publicação para todos que usam o app.
- **Mudou o app → sobe o cache em `sw.js` e a versão no rodapé** (Convenções, seção 4). Sem isso, quem instalou continua
  com a versão antiga.
- **Repositório público:** nada de segredo nem dado pessoal (Convenções, seção 5).
- **Contornos são esquemáticos** (DEC-03): o app não decide de que lado da divisa fica um endereço.
