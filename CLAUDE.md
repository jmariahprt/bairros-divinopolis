# CLAUDE.md · bairros-divinopolis (BDV) · v1.0

13/12/2026 · Regras para o Claude neste repositório. Leia também `docs/00_governanca/LEIA_PRIMEIRO.md`.

## O projeto
PWA estático (sem servidor, login nem coleta de dados) com o mapa das 11 regiões de planejamento de Divinópolis/MG e os
bairros de cada uma. Publicado pelo GitHub Pages a partir da `main` (DEC-01). Repositório **público**.

## Regras
1. **Branches (DEC-02):** trabalhar só na `dev`; commit e push na `dev`; abrir PR `dev → main`. **Nunca fazer merge na
   `main`**: o merge do PO é a publicação para todos os usuários.
2. **Mudou qualquer arquivo do app** (`index.html`, `manifest.webmanifest`, `sw.js`, `icones/`): subir a versão do cache
   em `sw.js` (`bairros-div-vN`) e a versão no rodapé do `index.html`, e registrar no `CHANGELOG.md`, no mesmo commit.
3. **Testar antes do PR:** abrir o app num navegador do tamanho de um celular (390 × 844), conferir sem erros no console,
   service worker ativo, manifest lido, busca "bom pastor" → 4 · Noroeste.
4. **Público:** nada de segredo nem dado pessoal. Rodar `python scripts/verificar_segredos.py` antes do commit.
5. **Documentos:** padrão `BairrosDiv_<Documento>_vX.Y`; a versão anterior vai para `_arquivo/` sem renomear; Índice de
   Versões no mesmo commit (Convenções, seção 4). Códigos da NOMENCLATURA (DEC, ATV, PND, ACH, SES).
6. **Dados do mapa:** objeto `G` (contornos) e lista `R` (regiões e bairros) no script do `index.html`. Contornos
   reproduzíveis com `python scripts/vetorizar_regioes.py --aplicar` (DEC-03). Nomes ajustados: DEC-04.
7. **PC:** depois do merge, o PO roda `scripts\sincronizar_pc.cmd`; o Claude confere no PC o tamanho de cada arquivo.
