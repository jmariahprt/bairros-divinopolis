# Convenções do repositório bairros-divinopolis (BDV)

v1.0 · 13/12/2026 · Adaptação das Convenções v1.0 do `wa-soucafe-gourmet` e do roteiro `Soucafe_Padrao_Pastas_v1.0`, por
decisão do PO (DEC-02). Em caso de dúvida, este documento manda.

## 1. Seções

| Pasta | O que guarda |
| --- | --- |
| raiz | **O app** (código servido pelo GitHub Pages): `index.html`, `manifest.webmanifest`, `sw.js`, `icones/`, `.nojekyll` · e a configuração: `README.md`, `CLAUDE.md`, `CHANGELOG.md`, `.gitignore`, `.gitattributes` |
| `scripts/` | Espelho do PC, verificação de segredos, vetorização das regiões |
| `docs/00_governanca` | Convenções, NOMENCLATURA, Índice de Versões, Decisões, Mapa de Migração, LEIA_PRIMEIRO |
| `docs/03_produto_e_marca` | Textos para quem usa e divulga o app: Guia de Instalação, QR code |
| `docs/04_tecnico` | Documentação técnica do app |
| `docs/05_cronograma` | Plano de Atividades |
| `docs/06_sessoes` | Resumos de sessão |
| `docs/07_referencias` | Imagens de origem do mapa (sem controle de versão) |
| `_arquivo/` | Versões superadas, nas mesmas seções de `docs/` (nunca editar nem apagar) |
| `_entrada/` | Só no PC, fora do Git: o que chegou e ainda não foi tratado |

As seções 01 e 02 não são usadas. Os números são fixos em todos os projetos e não são reaproveitados.

## 2. Nome dos arquivos

- **Documento que nós produzimos:** `BairrosDiv_<Documento>_vX.Y.<ext>` (ex.: `BairrosDiv_Documentacao_Tecnica_v1.1.md`).
  `<Documento>` é fixo para sempre: palavras com inicial maiúscula, separadas por `_`, sem acento e sem espaço.
- **Resumo de sessão:** `BairrosDiv_Resumo_Sessao_AAAA-MM-DD.md`; o número (SES-nn) fica no título.
- **Referência (07):** nome descritivo, sem espaço nem acento.
- **Código do app:** sem versão no nome (o Git guarda o histórico). A versão do app fica no rodapé do `index.html` e no
  `CHANGELOG.md`; a versão do cache fica em `sw.js`.

## 3. Versão

| Parte | Quando sobe |
| --- | --- |
| MAIOR | Mudança de modelo ou de escopo (ex.: polígonos por bairro) |
| MENOR | Revisão de conteúdo com decisão nova (ex.: bairro incluído) |
| CORREÇÃO | Ajuste pontual sem decisão nova (`v1.1.1`) |

Fonte e publicação têm a mesma versão (`.md` é a fonte e `.pdf` a publicação).

## 4. Ciclo de uma versão nova

1. Gere a versão nova com o nome padrão.
2. Mova a anterior de `docs/<seção>/` para `_arquivo/<mesma seção>/`, sem renomear (`git mv`).
3. Atualize `docs/00_governanca/INDICE_VERSOES.md` e, se vier de decisão, `DECISOES.md`.
4. **Mudou o app?** Suba o cache em `sw.js` e a versão no rodapé, e registre no `CHANGELOG.md`.
5. Um commit na `dev`: `docs(<seção>): <Documento> vX.Y — <motivo>` ou `feat(app): vX.Y — <motivo>`.
6. PR `dev → main`. **O merge do PO é a publicação** (GitHub Pages).

## 5. Segredos e dados pessoais

O repositório é **público** e a `main` vai para a internet. Nunca entram senhas, tokens, chaves, nem dados pessoais
(listas de pessoas, telefones, endereços). O `scripts/pre-commit` roda `scripts/verificar_segredos.py --staged` em todo
commit no PC.
