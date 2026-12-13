# Registro de Decisões · bairros-divinopolis (BDV)

Atualizado em 13/12/2026 (SES-01) · Códigos da NOMENCLATURA v1.0. Regra: decisão tomada → muda o status aqui, com data,
no mesmo commit do documento que ela altera.

| ID | Decisão | Atividade | Status |
| --- | --- | --- | --- |
| DEC-01 | **Hospedagem no GitHub Pages**, como PWA estático (sem servidor, login nem coleta de dados), no repositório **público** `jmariahprt/bairros-divinopolis`, para outras pessoas usarem o mapa no celular como fonte de consulta, instalável e offline. | — | **Tomada em 13/12 (~11h41) pelo PO**, entre GitHub Pages e Netlify Drop |
| DEC-02 | **Padrão de repositório e de pastas** (Convenções do `wa-soucafe-gourmet` + `Soucafe_Padrao_Pastas_v1.0`): `docs/00`–`07`, `_arquivo/`, `_entrada/` fora do Git, `dev` = trabalho, `main` = publicado, **merge do PR pelo PO = publicação**. Espelho no PC em `G:\!jmariah_2k26\divinopolis\mapa`, via `scripts\inicializar_pc.cmd` (uma vez) e `scripts\sincronizar_pc.cmd` (dia a dia). O Claude faz commit/push na `dev` e abre o PR (app do Claude no GitHub liberado pelo PO em 13/12). | ATV-05 · ATV-06 | **Tomada em 13/12 (11h57) pelo PO**: estrutura e de-para aprovados |
| DEC-03 | **Contornos das regiões por vetorização da imagem por cor** (`docs/07_referencias/Mapa_Regioes_Planejamento_Legenda.webp`, mapa do Plano Diretor de 2013). Resultado esquemático: sem escala e sem georreferência. Reproduzível com `scripts/vetorizar_regioes.py`. Trocar por malha oficial quando houver (ATV-02). | ATV-02 | Adotada na v1.0 (13/12), publicada com o aval do PO |
| DEC-04 | **Ajustes nos nomes da fonte:** grafia corrigida (Niterói, Nossa Senhora de Lourdes, São Cristóvão, Nova Suíça, Santa Lúcia, São João de Deus, Vivendas das Exposições, Nossa Senhora das Graças, "Cond." Recanto das Águas) e "Centro" da região 9 = **"Centro (distrito)"**. Repetições da fonte mantidas (Chácaras Belo Horizonte, São Miguel, Chácaras Santa Mônica). | ATV-01 | **Proposta** · grafias aplicadas na v1.0; o "Centro (distrito)" aguarda confirmação do PO |
| DEC-05 | **Prefixo `BairrosDiv_`** nos documentos e **sigla BDV** nas citações cruzadas. | ATV-04 | **Tomada em 13/12 (11h57) pelo PO** |
