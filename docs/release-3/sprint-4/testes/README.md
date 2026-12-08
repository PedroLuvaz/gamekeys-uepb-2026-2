# Testes e evidências da Sprint 4

Usar o [Plano de Qualidade e Testes R3](https://docs.google.com/document/d/1mDdxtrJHCuWBl0R0OGmVV3VwQGZiLs9ScUxhb2EYeUE/edit?usp=drivesdk) e a [planilha de acompanhamento QA R3](https://docs.google.com/spreadsheets/d/14KzBixl4VSOzBkbSITEfVc2ihrQ2HK34rmzvcPPHFSg/edit?usp=drivesdk). A pasta de trabalho no Drive é [Qualidade da Sprint 4](https://drive.google.com/drive/folders/1ftViNscvFUEe5k_hOoq5rCvycuXxa7DX).

Adicionar aqui os protocolos, roteiros, medições e evidências efetivos, com a chave do card no nome do arquivo. Só entram resultados com evidência conferida.

- [GK-70 — protocolo de isolamento](GK-70-isolamento.md): preencher os casos e registrar as medições e evidências.
- [GK-75 — protocolo de usabilidade](GK-75-usabilidade.md): protocolo preenchido em 03/12 ([cópia no Drive](https://docs.google.com/document/d/1_tQObHYLsSilWjSeOMpKWz76DX1piYDsLs-RPOlJOU4/edit)). Sessões de 08/12 na homologação: 4 de 5 sem ajuda em até 300 s, média 224,2 s ([planilha de registro](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit)); consolidado na GK-176 e aceito pelo PO.
- GK-155: matriz de testes, acompanhamento de riscos e parecer de QA, no [pré-relatório de QA da Sprint 4](Pre-Relatorio-QA-Sprint-4.md) ([Drive](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit)).
- [Registro de homologação de 08/12/2026](REGISTRO-QA-2026-12-08-homologacao.md): homologação publicada no `ad76e77` na noite de 07/12; smoke de 08/12 QA-R3-033 com 25/25 ([API](qa/qa_r3_033_smoke.py), [tela](qa/qa_r3_033_tela.cjs), [resultado](QA-R3-033-smoke-homologacao-2026-12-08.json)). Sessões da GK-75 liberadas ([planilha de registro](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit)).
- [Registro de QA de 08/12/2026](REGISTRO-QA-2026-12-08.md): validação independente da GK-18 (GK-166) e da GK-20 (GK-169) na `main` `ad76e77`. API: 27/27 ([roteiro](qa/qa_gk166_gk169_api.py), [resultado](GK-166-GK-169-api-2026-12-08.json)); tela: 12/12 ([roteiro](qa/qa_gk166_gk169_tela.cjs)); GK-70 com o cancelamento ([JSON](GK-70-isolamento-main-2026-12-08.json)); QA-R3-034 completo.
- [Registro de QA de 07/12/2026](REGISTRO-QA-2026-12-07.md): ponto de controle na `main` `46a8b83`. CI verde, homologação bloqueada de novo, QA-R3-013 e 027 liberados pelo PO, proposta para o prazo da GK-75 e tabela de hashes antigos e novos da correção de autoria.
- [DoD da Sprint 4](DoD-Sprint-4-QA.md): conferência item a item da DoD de cada história, com evidência (07/12; GK-18 e GK-20 em 08/12).
- [Roteiros da GK-18 e da GK-20](GK-18-GK-20-roteiros.md): QA-R3-010 a 016 e 025 a 029 com as decisões do PO de 07/12; executados em 08/12.
- [Registro de QA de 06/12/2026](REGISTRO-QA-2026-12-06.md): QA-R3-034 (Q-06), mensagens das telas novas, inclusive com a API fora do ar; 10/10 aprovadas nas telas existentes ([roteiro](qa/qa_r3_034_mensagens.cjs), [Drive](https://docs.google.com/document/d/1aHZbX7K2zRUNvn2Z3dWK7WbOY-rtZQvmJ8Ej42tV5tI/edit)).
- [Registro de QA de 05/12/2026](REGISTRO-QA-2026-12-05.md): versão integrada na `main` `225d61d`. Driver GK-70 executado (GK-163, [evidência JSON](GK-163-isolamento-main-2026-12-05.json)), QA-R3-023 na tela, regressão e duplicidade. Homologação bloqueada ([Drive](https://docs.google.com/document/d/152K64m7dl4E6n0wis1ukiyf0qx-8DqnLG_SC4Zqv5rg/edit)).
- [Validação GK-172 e GK-174 (Wagner, 05/12)](GK-172-GK-174-validacao-2026-12-05.md): biblioteca e titularidade.
- [Registro de QA de 03/12/2026](REGISTRO-QA-2026-12-03.md): validação independente da GK-19 (GK-161) e da GK-23 (GK-158), com os scripts em [qa/](qa/) ([Drive](https://docs.google.com/document/d/122w822pMjibWtakXYy8N_tSXFrPltzgB1JxhqT2x8xE/edit)).

Vincular cada evidência à US ou subtask correspondente e registrar a revisão por outro integrante. O [índice da Release 3](../../README.md) identifica os documentos e responsáveis.
