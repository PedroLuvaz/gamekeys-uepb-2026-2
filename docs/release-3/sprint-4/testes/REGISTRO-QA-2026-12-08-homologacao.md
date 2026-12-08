# Registro de QA — 08/12/2026 (homologação)

## GameKeys \| Release 3 \| Sprint 4 \| QA: Pedro Lucas Vaz de Andrade \| Caso QA-R3-033 (smoke da homologação) \| Cards GK-155 (GK-188) e GK-186

Este registro traz o smoke da homologação depois da publicação da noite de 07/12. A validação da GK-18 e da GK-20 na mesma versão está no [Registro de QA de 08/12](REGISTRO-QA-2026-12-08.md).

## Ambiente

| Campo | Registro |
|---|---|
| Data | 08/12/2026, manhã |
| Executor | Pedro (QA) |
| Versão | Homologação em [`ad76e77`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/ad76e77e8779ad52b01e7f7d3b94385adbce3f3b), o mesmo commit da `main` validado no Registro de 08/12 |
| Endereços | API: https://gamekeys-api.vercel.app · Web: https://gamekeys-web.vercel.app |
| Dados criados | 3 contas de QA descartáveis (`qa-smoke-…@example.com`), 1 pedido cancelado e 1 compra de R$ 19,90 (jogo mais barato da carga de demonstração). Nenhum jogo, preço ou dado de outro usuário foi alterado |

## Resultado


Na noite de 07/12, o DevOps (Rodrigo) aplicou as migrações pendentes no banco de homologação e reexecutou o workflow. A publicação do `ad76e77` foi aprovada às 22h56 (Fortaleza), 01h56 de 08/12 em UTC ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743), tentativa 2). O PO também conferiu a versão publicada.

Na manhã de 08/12, o QA executou o smoke na homologação. Usou o mínimo de efeito no ambiente compartilhado: três contas de QA descartáveis (duas no roteiro da API e uma no da tela), um pedido cancelado (o estoque volta) e uma compra de R$ 19,90.

| Verificação | Resultado | Status |
|---|---|---|
| Versão publicada | `/saude/versao` devolve `ad76e77e8779ad52b01e7f7d3b94385adbce3f3b`, o mesmo commit da `main` validado acima; `/saude/banco` ok | APROVADO |
| Catálogo, busca e filtros (GK-20) | 23 jogos; `LAMINA` acha só "Lâmina do Sertão"; Ação de 149,90 a 199,90 traz os 2 jogos das bordas; termo inexistente volta vazio | APROVADO |
| Conta nova (GK-17, GK-23, GK-19) | Cadastro e login; biblioteca e histórico vazios; administração 403; biblioteca sem token 401 | APROVADO |
| Cancelamento (GK-18) | Pedido pendente vira cancelado, sem chaves; o jogo segue disponível; cancelar de novo: 409 | APROVADO |
| Compra e biblioteca | Pagamento entrega a chave; a chave aparece na biblioteca; o histórico mostra o pedido entregue e o cancelado; pedido pago não pode ser cancelado | APROVADO |
| Isolamento (GK-49, GK-70) | Outro cliente abre o pedido: 404 igual ao inexistente; a biblioteca dele continua vazia | APROVADO |
| Tela publicada | Catálogo carrega; busca `LAMINA` na tela; cadastro e login; biblioteca vazia com convite; histórico vazio em português; "Acesso restrito" na administração | APROVADO |

**QA-R3-033: 25 de 25 verificações aprovadas** (19 na API e 6 na tela).
- Evidência: [resultado da API](QA-R3-033-smoke-homologacao-2026-12-08.json).
- Roteiros: [API](qa/qa_r3_033_smoke.py) e [tela](qa/qa_r3_033_tela.cjs).

A API pública mostra só "Disponível", não a quantidade de chaves. A devolução exata do estoque no cancelamento foi medida no banco local, no QA-R3-010.

Com a publicação, o item de homologação da DoD fica atendido na GK-17, GK-23, GK-49, GK-18 e GK-20. As sessões da GK-75 (QA-R3-030) ficam liberadas, com uma [planilha de registro no Drive](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit).

## Indicadores atualizados

- **Q-08:** **33 de 34 casos executados e aprovados (97%)**, mais 1 extra. Falta só o QA-R3-030 (sessões da GK-75).
- **Homologação da DoD:** atendida em GK-17, GK-23, GK-49, GK-18 e GK-20. A GK-19 já estava publicada desde 03/12.
- **Aceite do PO:** o PO registrou no Jira uma validação funcional da versão publicada, limitada a quatro itens (catálogo, busca e filtros, histórico e opção de cancelar). O próprio PO escreveu que isso não é o aceite formal. Os aceites seguem pendentes.

## Como repetir

1. `python qa/qa_r3_033_smoke.py`. A variável `API` aponta para outra URL; `COMMIT_ESPERADO` confere a versão.
2. `node qa/qa_r3_033_tela.cjs <pasta>`. A variável `WEB` aponta para outra URL.
