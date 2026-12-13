# BairrosDiv · Documentação técnica · v1.1

**Data:** 13/12/2026 · **PO:** Jmariah (conta GitHub `jmariahprt`) · **Sigla:** BDV · Substitui a v1.0 (`_arquivo/04_tecnico/PWA_Bairros_Divinopolis_v1.0`): ícones em `icones/`, cache `v2`, repositório no padrão (DEC-02) e script de vetorização.

| Item | Valor |
|---|---|
| Endereço público (para divulgar) | https://jmariahprt.github.io/bairros-divinopolis/ |
| Repositório | https://github.com/jmariahprt/bairros-divinopolis (público) · `dev` = trabalho · `main` = publicado |
| Pasta no PC | `G:\!jmariah_2k26\divinopolis\mapa` (espelho do GitHub, atualizada pelo `scripts\sincronizar_pc.cmd`) |
| Hospedagem | GitHub Pages: *Deploy from a branch*, `main` / `(root)`, HTTPS obrigatório |
| Versão do app · cache offline | App **v1.1** (rodapé do app) · cache `bairros-div-v2` (em `sw.js`) |
| Cópia privada no Claude | https://claude.ai/artifact/3gQVaZpQoHyXqE8WaSF2WY (sem modo offline, sem instalação) |

---

## 1. O que é

É um aplicativo web instalável (PWA) que mostra as **11 regiões de planejamento de Divinópolis/MG** e os **216 bairros e localidades** distribuídos entre elas. A pessoa pode:

- tocar numa região do mapa, ou na legenda, para ver a lista de bairros dela;
- buscar um bairro pelo nome. A busca ignora acentos e maiúsculas e mostra em que região o bairro fica;
- instalar o app na tela inicial do celular e usá-lo sem internet depois do primeiro acesso.

É um site estático: não tem servidor, banco de dados, login nem coleta de dados.

## 2. Arquivos do repositório

O app fica na raiz (código, como nas Convenções); a documentação segue o padrão de pastas.

| Arquivo | Função |
|---|---|
| `index.html` | O app completo: HTML, CSS, JavaScript, contornos das regiões (SVG) e listas de bairros |
| `manifest.webmanifest` | Nome, ícones, cores e modo `standalone`. É o que torna o app instalável |
| `sw.js` | Service worker que guarda os arquivos em cache para uso offline |
| `icones/` | `icon-192.png`, `icon-512.png` (Android/Chrome), `icon-maskable-512.png` (margem extra para as máscaras do Android), `apple-touch-icon.png` (180×180, iPhone/iPad) |
| `.nojekyll` | Faz o GitHub Pages servir os arquivos como estão, sem processar os `.md` |
| `scripts/vetorizar_regioes.py` + `regioes_vetorizadas.json` | Refaz os contornos a partir da imagem de referência (seção 4); `--aplicar` troca o objeto `G` no `index.html` |
| `scripts/sincronizar_pc.cmd` · `inicializar_pc.cmd` | Espelho PC ↔ GitHub (uso diário · uso único) |
| `scripts/verificar_segredos.py` + `pre-commit` | Bloqueia commit com segredo (o repositório é público) |
| `docs/`, `_arquivo/` | Governança, documentação, referências e versões superadas (padrão de pastas) |

## 3. Arquitetura

### 3.1 index.html
- **Fontes:** só as fontes do sistema (`system-ui`), sem Google Fonts, para funcionar offline.
- **Tema:** acompanha o modo claro/escuro do aparelho (`light-dark()`).
- **Dados embutidos no script:**
  - `G`: objeto com as chaves `"1"` a `"11"`. Cada região tem `d` (o caminho SVG, no sistema de coordenadas `viewBox="0 0 482 475"`) e `cx`/`cy` (a posição do número da região).
  - `R`: lista das 11 regiões com `n` (nome), `c` (cor) e `b` (os bairros, separados por `;`). A ordem da lista é o número da região (o 1º item é a região 1).
- **Busca:** a função `norm()` remove os acentos (`NFD`) e põe tudo em minúsculas. A busca começa com 2 caracteres e mostra até 12 resultados. Quando sobra um único resultado, o app abre a região e destaca o bairro.
- **Instalação:** o botão "Instalar no celular" aparece quando o navegador dispara `beforeinstallprompt` (Chrome/Samsung Internet no Android). No iPhone, aparece um texto com o caminho manual: Compartilhar → Adicionar à Tela de Início.

### 3.2 sw.js (modo offline)
- **Instalação:** guarda em cache o `index.html`, o manifest e os 4 ícones, sob o nome `bairros-div-v2`.
- **Busca de arquivos:** a estratégia é *network-first*. O app tenta a rede primeiro e, se der certo, atualiza o cache. Sem rede, usa o que está em cache, e se nem isso existir devolve o `index.html`.
- **Ativação:** apaga os caches com nome diferente do atual.
- Consequência: quem abre o app com internet sempre recebe a versão mais nova, e quem está offline vê a última versão que baixou.

### 3.3 Regiões (cores do mapa original)

| Nº | Região | Cor | Nº de bairros |
|---|---|---|---|
| 1 | Central | `#bcf572` | 14 |
| 2 | Sudeste | `#ffbfbf` | 36 |
| 3 | Nordeste | `#ffd47c` | 19 |
| 4 | Noroeste | `#9cffe7` | 22 |
| 5 | Sudoeste | `#f5e5be` | 19 |
| 6 | Nordeste Distante | `#dec39d` | 16 |
| 7 | Oeste | `#91bdda` | 14 |
| 8 | Sudoeste Distante | `#ffabdc` | 26 |
| 9 | Noroeste Distante | `#afafaf` | 8 |
| 10 | Noroeste Rural | `#ffecbd` | 29 |
| 11 | Sudoeste Rural | `#e0ffbc` | 13 |

## 4. Origem dos dados

- **Imagens de origem** (em `docs/07_referencias/`): `Mapa_Regioes_Planejamento_Legenda.webp` (base da vetorização e das listas), `Mapa_Regioes_Plano_Diretor_2013.jpg` (o mesmo mapa, esticado na horizontal) e `Mapa_Perimetro_Urbano_e_Rural.webp` (posição das localidades rurais).
- **Fonte:** o "Mapa das Regiões" do Plano Diretor Participativo de Divinópolis, publicado em 21/03/2013 no blog planodiretordedivinopolis.wordpress.com. O blog só tem a imagem do mapa, sem shapefile e sem tabela. As listas de bairros vieram de uma versão da mesma imagem com a legenda completa, enviada por jmariah.
- **Como os contornos foram feitos (DEC-03, reproduzível com `scripts/vetorizar_regioes.py`):** a imagem foi vetorizada pelas cores. Cada pixel do mapa foi classificado pela cor mais próxima entre as 11 cores da legenda (mais branco e preto). Depois vieram uma limpeza morfológica (OpenCV: *open* 2×2, *close* 7×7 e *dilate* 3×3), a extração dos contornos externos e a simplificação com `approxPolyDP` (tolerância 0,8 px). O resultado é um esquema: **não tem escala nem georreferência**.
- **Ajustes feitos nos nomes:**
  - grafia corrigida: Niterói, Nossa Senhora de Lourdes, São Cristóvão, Nova Suíça, Santa Lúcia, São João de Deus, Vivendas das Exposições, Nossa Senhora das Graças;
  - "Cod. Recanto das Águas" virou "Cond. Recanto das Águas";
  - o "Centro" da região 9 virou **"Centro (distrito)"**, para não confundir com o Centro da região 1. Confirmado pelo PO: é o centro de um distrito de Divinópolis (DEC-04, 13/12).
- **Repetições que já estão na fonte (mantidas):** Chácaras Belo Horizonte (regiões 2 e 11), São Miguel (5 e 6), Chácaras Santa Mônica (9 e 10).

## 5. Limitações conhecidas

1. Os contornos são aproximados. O app não serve para decidir de que lado da divisa fica um endereço.
2. As listas de bairros são de 2013. Loteamentos e condomínios mais novos podem estar faltando.
3. Não existe uma divisão oficial por bairro com polígonos. O mapa desenha só as regiões, e os bairros aparecem como listas.
4. O modo offline só começa a funcionar depois que o app é aberto pelo menos uma vez com internet.

## 6. Manutenção

### 6.1 Regra de ouro
**Toda vez que um arquivo do app mudar, aumente o número da versão do cache em `sw.js`** (hoje `bairros-div-v2` → `bairros-div-v3`) e a versão no rodapé do `index.html`. Isso força a limpeza dos caches antigos nos celulares que já instalaram o app.

### 6.1.1 Fluxo de publicação (DEC-02)
O Claude faz commit e push na `dev` e abre o PR `dev → main`. **O merge aprovado pelo PO é a publicação**: o GitHub Pages publica a `main` em 1 a 2 minutos. Depois do merge, o PO roda `scripts\sincronizar_pc.cmd` para o PC ficar igual ao GitHub.

### 6.2 Incluir, renomear ou mover um bairro
1. Na branch `dev`, abra `index.html`.
2. Procure a linha `{n:"<Região>",c:"...",b:"..."}` e edite o texto de `b`, com os bairros separados por `;`. Não use `;` dentro do nome de um bairro.
3. Atualize o número total de bairros nesta documentação, se mudar.
4. Aumente a versão do cache em `sw.js` e a do rodapé (6.1), no mesmo commit, e registre no `CHANGELOG.md`.
5. PR `dev → main`; o merge do PO publica (6.1.1).

### 6.3 Trocar os contornos (por exemplo, com uma malha oficial)
- Para refazer a partir da imagem: `python scripts/vetorizar_regioes.py --aplicar`.
- Se vier um shapefile ou GeoJSON oficial (IBGE "Malha de Bairros – Censo 2022" ou da Prefeitura), converta para caminhos SVG numa projeção simples. O mais fácil é refazer o objeto `G` com o mesmo formato (`d`, `cx`, `cy`) e trocar o `viewBox` do `<svg id="map">`.
- Com polígonos por bairro, dá para evoluir o app para destacar o bairro no mapa, além da região. Isso exige mudar a estrutura dos dados (de região→lista para polígonos de bairro com o atributo região).

### 6.4 Trocar os ícones
Gere PNGs de 192×192, 512×512, 512×512 *maskable* (com uns 20% de margem) e 180×180 em `icones/`, mantenha os mesmos nomes de arquivo e aumente a versão do cache.

### 6.5 Publicar de novo do zero
1. Crie um repositório público.
2. Envie o conteúdo do repositório (ou clone este e troque o `origin`).
3. Vá em *Settings → Pages → Deploy from a branch → main / (root) → Save*.
4. O endereço fica `https://<usuario>.github.io/<repositorio>/`.

## 7. Checklist de teste após mudanças

- [ ] O endereço público abre e as 11 regiões aparecem no mapa.
- [ ] Clicar numa região mostra a lista certa. Clicar de novo desmarca.
- [ ] A busca por "bom pastor" mostra **4 · Noroeste**, e a busca por "niteroi" (sem acento) encontra Niterói.
- [ ] Ferramentas do desenvolvedor → *Application*: o manifest é lido sem erros e o service worker está "activated".
- [ ] No Android, o botão "Instalar no celular" aparece e o app abre em tela cheia.
- [ ] Com o modo avião ligado, o app instalado continua abrindo.

## 8. Histórico

| Versão | Data | Mudança |
|---|---|---|
| 1.0 | 13/12/2026 | Primeira publicação: mapa vetorizado, busca, PWA com modo offline, GitHub Pages |
| 1.1 | 13/12/2026 | Repositório no padrão (DEC-02): ícones em `icones/`, cache v2, `.nojekyll`, versão no rodapé, scripts de espelho PC, de segredos e de vetorização |
