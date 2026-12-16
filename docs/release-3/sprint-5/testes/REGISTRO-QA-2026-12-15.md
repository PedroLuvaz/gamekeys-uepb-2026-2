# Registro de QA — 15/12/2026

## GameKeys \| Release 3 \| Sprint 5 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-195 (GK-221) e GK-189

Primeiro dia da Sprint 5. O plano de QA e a matriz da sprint foram preenchidos e o caso QA-R3-050 (GK-189) foi executado na homologação. Os horários estão em Fortaleza.

## 1\. Plano e matriz da Sprint 5 (GK-221)

O [Plano de Qualidade e Testes da Sprint 5](Plano-QA-Sprint-5.md) foi preenchido a partir do modelo do Wagner de 13/12 ([versão oficial no Drive](https://docs.google.com/document/d/1_zLFxqTxFJkimlQasha9gq07ka9gVvY3Zn1Geyss2cY/edit)). Ele traz:

- papéis e independência;
- metas Q-01 a Q-15 com a referência da Sprint 4;
- a matriz QA-R3-035 a 054;
- riscos, incluindo duas propostas do QA (RQ-06 e RQ-07);
- DoD, cronograma e fontes.

A revisão é do Wagner.

## 2\. QA-R3-050: reprodução da GK-189 (pagamento no celular)

| Campo | Registro |
|---|---|
| Ambiente | Homologação, [gamekeys-web.vercel.app](https://gamekeys-web.vercel.app), `/saude/versao` = `245b133` |
| Data | 15/12/2026, por volta das 23h35 |
| Roteiro | [qa/qa_gk189_mobile.cjs](qa/qa_gk189_mobile.cjs): conta descartável, jogo id 23 (R$ 19,90), carrinho, finalização e tela do pedido; mede o botão "Confirmar pagamento" sem pagar e depois cancela o pedido, devolvendo a chave |
| Evidência | [GK-189-reproducao-2026-12-15.json](GK-189-reproducao-2026-12-15.json). As capturas ficam com o QA |

| Aparelho emulado | Área visível | Botão "Confirmar pagamento" | Visível sem rolar? | Rolagem até o botão |
|---|---|---|---|---|
| Android 360 × 800 | 360 × 800 | 270 × 41 px, topo em 760 px | Não, corta na borda inferior | 1 px |
| Pixel 7 | 412 × 839 | 322 × 41 px, topo em 760 px | Sim | 0 |
| iPhone 13 | 390 × 664 | 300 × 41 px, topo em 760 px | Não | 137 px |

O que se confirma:

- **A ação principal fica abaixo da dobra** em telas de altura menor. Antes dela vêm o cabeçalho de duas linhas, "Continuar comprando", a tabela de itens, o resumo e as três opções de pagamento.
- **O botão tem 41 px de altura**, abaixo dos 44 px recomendados para alvo de toque (Apple) e dos 48 dp do Android.
- **O texto é claro** ("Confirmar pagamento") e o contraste é alto (texto escuro sobre verde-limão).
- Não há rolagem horizontal.

**Leitura do QA:** o achado da S3 tem uma explicação plausível e reproduzível: em celulares de altura menor o botão não aparece sem rolar. **Não é falha técnica**, porque o pagamento funciona; é um problema de usabilidade de prioridade média, como a GK-189 já classifica.

Sugestões para o responsável (Rodrigo):

- no celular, levar o resumo e o botão para antes da tabela de itens, ou fixar uma barra de pagamento no rodapé;
- aumentar o botão para pelo menos 44 px.

Se houver ajuste, o QA executa o QA-R3-051 (reteste no celular e regressão do checkout).

## 3\. GK-22 e GK-51 (PR #104): fora da validação do QA

A implementação é do Pedro ([PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104)), com CI verde: pytest 428/428 e 178 cenários Cypress. Pela regra de independência, **a validação é do Wagner** (GK-204 e GK-206). Este registro não conta esses casos (042 a 047) como executados pelo QA.

## Indicadores parciais (15/12)

- **Q-08:** 1 de 20 casos da Sprint 5 executados (QA-R3-050; o resultado reproduz o problema e não depende de ajuste).
- **Q-07:** 0 bugs críticos ou altos. A GK-189 continua com prioridade média.
- **Q-11 e Q-12:** nenhum PR da Sprint 5 mesclado até aqui.
