# Registro de QA — 17/12/2026

## GameKeys \| Release 3 \| Sprint 5 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-200 (GK-21) e GK-202 (GK-50)

Validação independente da API administrativa de jogos do [PR #106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106), do Wagner, aberto em 16/12 às 19h18. Os horários estão em Fortaleza. A execução foi na manhã de 17/12.

## 1\. Versões e ambiente

| Campo | Registro |
|---|---|
| PR #106 isolado | `590d9e1` (GK-21 e GK-50). CI do PR verde ([run 49919051761](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/49919051761)) |
| Integração com o PR #104 | Merge local do `53f102b` (GK-22 e GK-51) sobre o `590d9e1`, sem conflito. Serve para incluir a rota do lote na matriz de autorização da GK-50 |
| Ambiente | PostgreSQL 16 local, banco de teste. A API roda pela suíte do backend (TestClient), com as migrações 0001 a 0009 |
| Roteiro do QA | [qa/test_qa_gk21_gk50.py](qa/test_qa_gk21_gk50.py), escrito pelo QA e independente dos testes do autor |
| Evidência | [GK-200-GK-202-api-2026-12-17.json](GK-200-GK-202-api-2026-12-17.json) |
| Ainda não coberto | Homologação (o PR não está na `main`) e a interface (GK-199, sem PR) |

**Como repetir:** copie o roteiro para `backend/tests/` no commit a validar e rode `pytest tests/test_qa_gk21_gk50.py -v` com `TEST_DATABASE_URL` apontando para um banco de teste. Com `QA_EVIDENCIA=<arquivo.json>`, as respostas ficam gravadas.

## 2\. Suítes completas

| Versão | Ruff | Pytest |
|---|---|---|
| PR #106 (`590d9e1`) | Sem erros, formatação ok | 416 de 416 |
| PR #106 + PR #104 | Sem erros | 430 de 430 |

## 3\. Casos executados

| Caso | Cenário | Resultado | Situação |
|---|---|---|---|
| QA-R3-035 | Administrador cadastra jogo válido | 201. Jogo ativo, sem chaves, com os dados enviados. Aparece na busca do catálogo público e no detalhe, com gênero, plataforma e preço corretos, como "Esgotado" | **Aprovado** |
| QA-R3-036 | 12 cadastros inválidos: nome vazio, só espaços ou com 151 caracteres; preço negativo ou com 3 casas; classificação "13"; slug com maiúscula; capa que não é URL; descrição ausente; campos extras `ativo` e `chaves_disponiveis`; categoria inexistente | 422 em todos, com mensagem em português e sem texto técnico. Nenhum jogo gravado. Slug repetido: 409 sem duplicar | **Aprovado**, com a observação O-1 |
| QA-R3-037 | Editar nome e preço de um jogo já comprado | 200. O catálogo mostra o nome novo e R$ 79,90. O pedido antigo mantém R$ 49,90 no total, no item e no histórico, com as mesmas chaves e o estoque igual. Edição inválida (422), slug de outro jogo (409) e jogo inexistente (404) não alteram nada | **Aprovado**, com a observação O-2 |
| QA-R3-038 | Desativar jogo com pedidos (cenário 2 da GK-21) | 204, e 204 de novo ao repetir. O jogo sai do catálogo público (detalhe 404, fora da busca), mas não é apagado: `ativo = false`, estoque e as 4 chaves preservados. O comprador continua vendo pedido, histórico e biblioteca com as chaves. A administração lista o jogo como inativo. Ninguém consegue adicioná-lo ao carrinho (404), e a reserva de quem já o tinha no carrinho é recusada | **Aprovado**, com a observação O-3 |
| QA-R3-039 | Rotas novas sem token, com esquema Basic, assinatura adulterada, outra chave, `alg none` ou token vencido | 401 em todas: 30 chamadas no PR #106 e 36 com a rota do lote. Nada gravado | **Aprovado** |
| QA-R3-040 | Rotas novas chamadas por cliente | 403 com "Esta área é exclusiva de administradores." em todas: 5 rotas no PR #106 e 6 com o lote. Nada gravado | **Aprovado** |
| QA-R3-041 | Administrador; o mesmo token depois de rebaixar o perfil no banco; administrador desativado | Administrador: listagens 200, cadastro 201, edição 200, lote 201 e desativação 204. Rebaixado: 403 na hora, em todas. Desativado: 401 em todas. Nada gravado depois da perda de acesso | **Aprovado** |

**Total:** 7 de 7 casos aprovados na API, tanto no PR #106 isolado quanto integrado ao PR #104.

## 4\. Observações para o autor e o PO

Nenhuma delas bloqueia os critérios de aceite da GK-21 e da GK-50.

- **O-1 (mensagem, baixa, Q-06):** o nome de jogo inválido devolve "Informe um nome entre 2 e 120 caracteres.". A mensagem é a do cadastro de cliente, porque `MENSAGENS_POR_CAMPO["nome"]` vale para qualquer campo `nome`. Para jogo, a regra é de 1 a 150 caracteres, então a mensagem informa limites errados. **Sugestão:** um `field_validator` em `DadosDoJogo` com mensagem própria. O `traduzir_erro` já repassa mensagens de `ValueError`. Os demais campos (preço, classificação, slug e capa) recebem "Revise os dados informados.". Isso atende ao critério, mas a tela da GK-199 precisa indicar o campo, que vem em `loc`.
- **O-2 (decisão do PO):** depois da edição, o pedido antigo mostra o **nome novo** do jogo, porque o nome vem do cadastro atual. O **preço** gravado na compra é mantido, como pede a GK-21.
- **O-3 (tela, GK-199 ou PO):** um cliente que já tinha o jogo no carrinho continua vendo o item com preço e estoque depois da desativação. Só ao reservar recebe "Um dos jogos não está disponível." (404). A compra não acontece, mas o carrinho não avisa antes.

## 5\. Situação das subtarefas

- **GK-202 (GK-50):** matriz 401, 403 e sucesso executada nas 5 rotas novas e na rota do lote, com perda de acesso imediata ao rebaixar ou desativar. Falta repetir na `main` integrada e conferir na homologação, no smoke final (QA-R3-052).
- **GK-200 (GK-21):** cenários 1 e 2 aprovados na API. Pela entrega da subtarefa, falta a execução **em homologação**, depois do merge, e na interface, quando a GK-199 tiver PR.

## 6\. Pré-checagem da rastreabilidade Jira–GitHub (QA-R3-053)

A execução oficial do QA-R3-053 é em 19/12. Esta é uma pré-checagem de 17/12, às 9h20:

- **Campo "Desenvolvimento":** está vazio (`{}`) nos 13 cards da Sprint 5. Isso inclui GK-21, GK-50, GK-22 e GK-51, que têm PR aberto com a chave no nome do branch (`feature/GK-21-GK-50-...` e `feature/GK-51-GK-22-...`).
- **Busca JQL:** consultas por `development[pullrequests]`, `development[commits]` e `development[branches]` são recusadas pelo Jira.
- **Leitura do QA:** a integração ainda não está ativa no Jira. A configuração é da [GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197), do Rodrigo, e o QA repete a checagem quando ela for concluída.

Também foi encontrado um comentário de 16/12 na [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51), feito na conta do Pedro, sobre outra implementação local da história: branch `feature/GK-51-cadastro-chaves-lote-tudo-ou-nada`, commit `4ec3ca3`, sem PR. Esse branch não existe no GitHub. A implementação em revisão continua sendo a do PR #104. A decisão fica com a equipe, e a nota está na [conferência da DoD](DoD-Sprint-5-QA.md).

## 7\. Roteiro de conferência da GK-208 (driver GK-74)

O [protocolo da GK-74](https://docs.google.com/document/d/1B996g5vDRLbsYpT43BOx8P3Rt90QYOFNH1TP_t4kifM/edit) pede que o Pedro (GK-208) repita e confira, de forma independente, o ambiente, as contagens, o tempo e a linha da medição do Rodrigo (GK-207). Para isso, o QA preparou o roteiro [qa/qa_gk74_conferencia.py](qa/qa_gk74_conferencia.py).

**O que o roteiro faz:**

- roda os casos A a E do protocolo por HTTP, medindo do pedido à resposta;
- confere no banco as chaves e o estoque antes e depois, inclusive dos outros jogos;
- usa conta, jogo e códigos sintéticos próprios, e apaga tudo no fim;
- no caso D, cria um gatilho temporário que falha na linha 300 e o remove em seguida.

**Ensaio do roteiro:** foi feito em 17/12 na integração local dos PRs #104 e #106 (`76021ed`), com PostgreSQL local isolado e as migrações 0001 a 0009. Os 7 de 7 casos passaram:

| Caso | HTTP | Tempo | Inseridas |
|---|---|---|---|
| A, controle válido (500) | 201 | 0,046 s | 500 |
| B, chave existente na linha 250 | 409 | 0,009 s | 0 (linha 250 na mensagem) |
| C, repetida no lote (linha 400) | 409 | 0,007 s | 0 |
| D, falha na linha 300 | 503 | 0,009 s | 0 |
| D2, reenvio sem a falha | 201 | 0,032 s | 500 |
| E1 e E2, repetição de B e C | 409 | — | 0, outros jogos inalterados |

Evidência: [GK-208-ensaio-do-roteiro-2026-12-17.json](GK-208-ensaio-do-roteiro-2026-12-17.json). A limpeza foi conferida: 0 resíduos.

**Isto não é a medição do driver nem a validação independente da GK-51.** O código medido é do próprio Pedro, e o ensaio só comprova que o roteiro funciona. A medição oficial é do Rodrigo (GK-207), na versão integrada. A GK-208 roda este roteiro no mesmo commit e no mesmo tipo de ambiente da medição e compara os números. O roteiro nunca deve ser rodado na homologação nem em produção.

## Indicadores parciais (17/12)

- **Q-08:** 8 de 20 casos da Sprint 5 executados pelo QA (QA-R3-035 a 041 e 050). Os casos 035 a 041 serão repetidos na versão integrada.
- **Q-02:** as 5 rotas novas da GK-21 e GK-50 estão no inventário GK-49 do PR #106, e a do lote está no PR #104. Nenhuma está na `main` ainda.
- **Q-07:** 0 bugs críticos ou altos. A O-1 é de baixa severidade.
- **Q-11 e Q-12:** nenhum PR da Sprint 5 mesclado até as 9h de 17/12.
