# Resumo da sessão SES-01 · 13/12/2026 · bairros-divinopolis (BDV)

**PO:** Jmariah · **Duração:** ~09h50 às ~12h

## O que foi feito

1. **Dados do mapa:** a rede da sessão bloqueia o OpenStreetMap e o IBGE; a busca pelo Chrome esbarrou no servidor lotado.
   O PO enviou a imagem do mapa de regiões com a legenda de bairros, que virou a fonte (DEC-03).
2. **Mapa interativo** (página do Claude, privada): 11 regiões vetorizadas por cor, busca de bairro sem acento, 216 bairros.
3. **PWA:** manifest, service worker (offline), ícones, botão "Instalar no celular"; testado em navegador do tamanho de um celular.
4. **Publicação (DEC-01):** repositório público criado pelo Chrome; arquivos enviados pela tela do GitHub; GitHub Pages
   ativado (`main` / root). App conferido no ar: https://jmariahprt.github.io/bairros-divinopolis/
5. **Documentação v1.0** (md + pdf) e, em seguida, **padrão de repositório e de pastas** (DEC-02, DEC-05): estrutura,
   governança, scripts, documentação v1.1, de-para da pasta do PC, app v1.1 (ícones em `icones/`, cache v2).

## Achados

- **ACH-01:** o `mapa-das-regic3b5es.jpg` da pasta do PC é o mesmo mapa, esticado na horizontal (3172 × 2268): não serve
  para vetorizar com precisão. Fica como referência.
- **ACH-02:** o `bairros divino.txt` cita São Vicente, que não está em nenhuma lista do mapa. O PO confirmou que é só uma
  lista de interesse (fica em `_entrada\`).

## Decisões do PO às 12h05

- **ATV-01 Feito:** o "Centro" da região 9 é o centro de um distrito de Divinópolis; o app mantém "Centro (distrito)" (DEC-04 Tomada).
- **ATV-04 Descartada:** a sigla BDV (**B**airros de **D**i**V**inópolis) fica só na NOMENCLATURA deste repositório (DEC-05).

## Fechamento (~12h10)

- **ATV-05 Feito:** o PO rodou o `inicializar_pc.cmd`; a pasta `G:\!jmariah_2k26\divinopolis\mapa` é um clone na `dev`,
  com os 35 arquivos do repositório no tamanho certo e os 5 originais em `_entrada\`.
- **ATV-06 Feito:** PR #1 com merge do PO; o app v1.1 está no ar (cache v2; o cache v1 foi limpo no navegador do teste).
- O `inicializar_pc.cmd` da raiz do PC já cumpriu o papel e pode ser apagado (fica fora do Git).

## Guia de Instalação (~12h15)

- Mensagem de divulgação com o passo a passo para Android e iPhone, aprovada pelo PO, guardada em
  `docs/03_produto_e_marca/BairrosDiv_Guia_Instalacao_v1.0` (.md com o texto para copiar + .pdf com a prévia do
  WhatsApp, o QR code do link e as dúvidas comuns). QR code também em `BairrosDiv_QR_Code_v1.0.png`.

## Próximos passos

1. PO: depois do merge deste fechamento, rodar `scripts\sincronizar_pc.cmd`.
2. ATV-02 (malha oficial) e ATV-03 (localidades rurais) no Plano, quando o PO quiser.
