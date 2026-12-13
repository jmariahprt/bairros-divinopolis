# NOMENCLATURA · padrão comum a todos os projetos · v1.0

Aprovado pelo PO (Jmariah) em 23/11/2026. **Este arquivo é igual em todos os repositórios** (agente Soucafé, Soufia,
SouConecta, Hub Regional Mineiro, JMH e os próximos). Mudou aqui, muda em todos, com versão nova.
Só a seção 5 (de-para) é própria de cada projeto.

## 1. Princípios

1. **Um tipo, um código, em todo projeto.** Decisão é sempre DEC, atividade é sempre ATV, e assim por diante.
2. **O código diz o que a coisa é, não em que estado está.** O estado fica na coluna Status.
3. **O projeto só aparece em citação cruzada.** Dentro do próprio projeto, escreve-se só o código.
4. **O número não muda nunca.** Um código, depois de criado, não é renumerado nem reaproveitado.

## 2. Tipos

| Código | O que é | Onde vive | Status possíveis |
| --- | --- | --- | --- |
| **DEC-nn** | Decisão, técnica ou operacional | `docs/00_governanca/DECISOES.md` | Proposta → **Tomada** (data, hora e quem decidiu) → Superada (por DEC-xx) ou Descartada |
| **ATV-nn** | Atividade do plano/cronograma | Plano de Atividades (`docs/05_cronograma/`) | A fazer · Em andamento · Feito · Bloqueada · Decisão PO |
| **TST-nn** | Caso de teste | Planilha de homologação/testes (`docs/01_entregas/`) | Pendente · Passou · Falhou · Não se aplica |
| **PND-nn** | Pendência ainda sem atividade | Resumo da sessão e Plano | Aberta → virou ATV-xx · Fechada |
| **ACH-nn** | Achado: problema, risco ou fato novo descoberto | Resumo da sessão | Aberto → virou DEC-xx/ATV-xx · Resolvido |
| **ENT-n** | Entrega ou marco de aceite | README e `docs/01_entregas/` | Prevista · Aceita |
| **SES-nn** | Sessão de trabalho (numeração contínua por projeto) | `docs/06_sessoes/` | — |

Regras:
- Numeração **por projeto**, com dois dígitos no mínimo (DEC-01, ATV-07, TST-53). Passou de 99, segue com três.
- Uma decisão nasce **Proposta** no momento em que é registrada, para já ter referência estável. Vira **Tomada** só com
  a decisão do PO no chat ou por escrito, com data e hora.
- Achado relevante vira DEC (se pede escolha) ou ATV (se só pede execução), citando o ACH de origem.

## 3. Siglas de projeto (só em citação cruzada)

| Sigla | Projeto | Repositório |
| --- | --- | --- |
| **AGS** | Agente Soucafé (wa-soucafe-gourmet) | `wa-soucafe-gourmet` |
| **SFA** | Soufia, atendimento multilíngue | `wa-soucafe-gourmet/docs/projeto_soufia` (até ter repositório próprio) |
| **SCN** | SouConecta / SouProsa | `SouConecta_3Entregas` |
| **HUB** | Hub Regional Mineiro | `hub-regional-mineiro` |
| **JMH** | JMH (serviços de TI e Serviço gerenciado de agentes de IA) | a criar |
| **BDV** | Bairros de Divinópolis (mapa / PWA de consulta) | `bairros-divinopolis` (público) |

Forma de citar: `SIGLA·TIPO-nn`, com ponto médio. Ex.: no agente, "SFA·DEC-02"; na Soufia, "AGS·DEC-33".
Projeto novo ganha sigla de 3 letras nesta tabela antes do primeiro registro.

## 4. Códigos de domínio

Códigos que descrevem o próprio produto (ex.: cadeias **C1–C4** e fases **F0–F2** do agente, fases **H0–H3** do Hub)
continuam livres, mas **todo código de domínio precisa estar no glossário do projeto**. Eles nunca usam as siglas
da seção 2.

## 5. De-para deste projeto (BDV)

Projeto criado em 13/12/2026 já no padrão: não há códigos antigos a migrar.

**Diferença em relação aos outros repositórios (DEC-05, decisão do PO em 13/12 12h05):** a linha da sigla **BDV** na
seção 3 existe só nesta cópia. A sigla é particular deste projeto e não vai para a NOMENCLATURA dos outros repositórios.
