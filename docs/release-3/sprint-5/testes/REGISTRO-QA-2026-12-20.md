# Registro de QA — 20/12/2026

## GameKeys \| Release 3 \| Sprint 5 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-195 (GK-222), GK-197, GK-194 e GK-208

Registro da tarde de 20/12 (Fortaleza). Cobre a conta de administrador de teste na homologação e a verificação da integração Jira–GitHub (QA-R3-053).

## 1\. Versão publicada

- Em 20/12, às 13h48 e 13h49, o Rodrigo mesclou o [PR #110](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/110) (roteiro do smoke) e o [PR #111](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/111) (registro de 19/12).
- `main` e homologação estão em `53e3fc9`. O código do produto é o mesmo de `22d798a`; mudaram só a documentação e o roteiro de QA.

## 2\. Conta de administrador de teste na homologação

- A conta foi criada pelo cadastro público da API (id 29) e promovida a `administrador` no banco da homologação, em 20/12.
- A senha é aleatória e foi entregue só por canal privado. Não aparece em Jira, planilha, PR ou registro.
- Conferência às 14h50, só com leitura:

| Verificação | Resultado |
|---|---|
| Login | 200, perfil `administrador` |
| `GET /administracao` | 200 |

- A conta libera:
  - a medição oficial da GK-74 (Rodrigo, GK-207);
  - a revisão dessa medição (Pedro, GK-208);
  - os fluxos de administrador da GK-200;
  - o smoke QA-R3-052.
- Depois dos testes, a conta será desativada (`ativo = false`).

## 3\. Integração Jira–GitHub (GK-197, QA-R3-053)

O app GitHub for Atlassian foi instalado no Jira e conectado ao repositório `PedroLuvaz/gamekeys-uepb-2026-2` em 20/12. Leitura do campo "Desenvolvimento" pela API do Jira, às 14h51:

| Card | Painel Desenvolvimento |
|---|---|
| GK-21 e GK-50 | 2 PRs mesclados cada |
| GK-199 | 2 PRs mesclados |
| GK-180 | 1 PR mesclado |
| GK-195 | 4 commits |
| GK-22, GK-51 e GK-196 | Ainda vazio: a sincronização do histórico não tinha terminado (`isStale`) |

**Teste ao vivo:** este registro foi enviado na branch `docs/GK-197-rastreabilidade-jira-github`, com a chave GK-197 na branch, no commit e no título do PR. O resultado entra na seção 4.

## 4\. Resultado do teste ao vivo

- O [PR #112](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/112) foi aberto às 14h51. Às 14h53, o campo "Desenvolvimento" da GK-197 já mostrava **1 PR aberto**, vindo da instância GitHub.
- **QA-R3-053: aprovado para PR.** Uma chave no título, na branch e no commit liga o PR ao card sem nenhum passo manual.
- O resumo do campo mostra só o item mais avançado, que é o PR. A branch e o commit são conferidos na tela do card.
- A GK-22, a GK-51 e a GK-196 seguiam vazias às 14h53, mesmo com a chave no PR #104 e na branch `docs/GK-196-relatorio-final-r3`. Isso depende da sincronização do histórico e será conferido de novo antes do fechamento.

**Pendente:** confirmar se o Rodrigo tem a permissão View Development Tools no projeto GK. Sem ela, ele não vê o painel.

---

# Noite de 20/12 (corte das 20h, Fortaleza)

## 5\. Versões publicadas à tarde e à noite

| Commit na `main` | O que entrou | CI | Homologação |
|---|---|---|---|
| `66843e5` | PR #110 (roteiro do smoke), aprovado pelo Rodrigo | [#537](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50652527234) verde | — |
| `53e3fc9` | PR #111 (registro de 19/12), aprovado pelo Rodrigo | [#538](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50652619927) verde | [#41](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50653006068) falhou; [#42](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50653034923) publicou |
| `a9d397f` | PR #112 (este registro, GK-197), aprovado pelo Rodrigo | [#545](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50684199266) verde | [#43](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50684534819) publicou |

Desde `22d798a` só entraram documentação e roteiros de QA. O código do produto (`backend/` e `frontend/`) é o mesmo.

**Indicadores:**
- **Q-11: 11 de 11.** Os PRs #101 a #108 e #110 a #112 foram mesclados com aprovação de outro integrante. O #109 foi fechado sem merge.
- **Q-12: 10 de 10** commits da `main` com CI verde na sprint.

## 6\. Revisão independente do driver GK-74 (GK-208)

**Evidência revisada:**
- medição do Rodrigo ([GK-207](https://pedrolucas0721.atlassian.net/browse/GK-207)), com o [JSON da execução](https://drive.google.com/file/d/1TmEF6LRpy5UJekiExYoPhdfUUPS4zunJ/view);
- [protocolo GK-74](https://docs.google.com/document/d/1B996g5vDRLbsYpT43BOx8P3Rt90QYOFNH1TP_t4kifM/edit).

| Item conferido | Resultado da conferência |
|---|---|
| Commit e ambiente | `53e3fc9` na homologação, publicado pela execução [#42](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50653034923). O JSON traz o SHA completo. Confere |
| Isolamento dos dados | Jogo sintético 75, só com códigos sintéticos. Confere: na homologação, o jogo 75 está inativo, fora do catálogo público e com 500 chaves disponíveis, compatível com o caso A |
| Método de tempo | `perf_counter` em volta da chamada HTTP, de ponta a ponta no cliente. Confere com o protocolo |
| QA-R3-049: controle válido (caso A) | 201; 500 de 500 inseridas; estoque de 0 para 500; 0,247 s. **Aprovado** |
| QA-R3-048: chave existente na linha 250 (caso B) | 409; linha 250 apontada; 0 inserções; estoque de 500 para 500; 0,183 s, dentro da meta de 5 s. **Aprovado** |
| Casos C, D e E na homologação | Não medidos. O caso D exige falha injetada no banco, o que não se faz na homologação. Ficam cobertos pela validação do Wagner (QA-R3-044 a 047, em 18/12) e pela repetição abaixo |
| Limitações da evidência | O JSON não guarda a data e a hora da execução nem o texto da mensagem de erro, só a linha. A data está no protocolo e no comentário da GK-207 (20/12, 19h24). Nada disso muda o resultado |

**Repetição independente** com o roteiro [`qa_gk74_conferencia.py`](qa/qa_gk74_conferencia.py):
- **Ambiente:** mesmo commit `53e3fc9`, com a API em `AMBIENTE=producao` e PostgreSQL 16 local isolado, com as 9 migrações aplicadas.
- **Resultado: 7 de 7.** Evidência: [GK-208-conferencia-53e3fc9-2026-12-20.json](GK-208-conferencia-53e3fc9-2026-12-20.json).

| Caso | HTTP | Tempo | Inseridas | Estoque antes e depois |
|---|---|---|---|---|
| A: 500 válidas | 201 | 0,037 s | 500 | 0 → 500 |
| B: linha 250 já existente | 409 ("problema na linha 250. Nenhuma chave foi gravada.") | 0,005 s | 0 | 500 → 500 |
| C: repetida no lote (linha 400 igual à 100) | 409 | 0,005 s | 0 | 500 → 500 |
| D: falha antes do commit (linha 300) | 503 | 0,007 s | 0 | 500 → 500 |
| D2: reenvio sem falha | 201 | 0,029 s | 500 | 500 → 1000 |
| E1 e E2: repetição de B e C | 409 e 409 | 0,005 s | 0 | 1000 → 1000 |

Em todos os casos, os outros jogos ficaram iguais.

**Parecer da GK-208: o driver DA-CON-I3-02 está atendido.** O cenário obrigatório (500 chaves com duplicidade na linha 250) teve zero gravações, estoque preservado, a linha indicada e resposta em 0,183 s na homologação. A atomicidade (C, D e E) foi confirmada em ambiente isolado no mesmo commit. O aceite do driver é do PO, na GK-74.

## 7\. Smoke da homologação (QA-R3-052)

- **Execução:** o Rodrigo rodou o roteiro do QA ([PR #110](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/110)) com a conta de administrador de teste. Resultado: **24 de 24** em `53e3fc9` ([comentário na GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194), 20/12, 19h24).
- **Conferência do QA, só com leitura:** o jogo do smoke ("QA Smoke S5 …", id 74) está inativo, com as 3 chaves do lote. Isso é compatível com o fluxo de administrador do roteiro: cadastrar, editar, cadastrar o lote, recusar a repetida e desativar.
- **Pendência documental:** anexar a saída do roteiro, com as 24 linhas e o código de saída 0.

## 8\. Regressão final (QA-R3-054)

- **Versão:** `main` em `a9d397f`, a mesma publicada na homologação. O código do produto é o mesmo de `53e3fc9`.
- **Resultado:**
  - Ruff e formatação ok;
  - **437 de 437** testes do backend (os 430 da `main` mais os 7 casos do QA, com o arquivo copiado em `backend/tests`, como prevê o cabeçalho dele). A suíte inclui GK-70, 100×20 (GK-129), GK-128, GK-110, o inventário GK-49 e os testes do lote;
  - build do frontend ok;
  - CI [#545](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50684199266) verde, com Cypress.
- **Aprovado.**

## 9\. Rastreabilidade Jira–GitHub (QA-R3-053), nova leitura às 19h55

- **GK-197:** o PR #112 aparece como mesclado.
- **GK-21, GK-50, GK-199, GK-180 e GK-195:** continuam vinculadas.
- **GK-22, GK-51 e GK-196:** continuam vazias cinco horas depois da instalação, embora o PR #104 tenha "GK-51 e GK-22" no título e na branch. Os vínculos novos funcionam; o histórico dessas três não foi sincronizado.
- **Correção sugerida:** reiniciar a sincronização do histórico (backfill) nas opções do app GitHub for Atlassian.
- **Resultado: aprovado com ressalva.**

## 10\. Homologação depois dos testes (só leitura, 19h55)

- **Jogos:** 26 cadastrados, 23 ativos (o catálogo público continua com 23) e 3 inativos:
  - 8 ("Lenda Esquecida"), que já existia;
  - 74 (smoke);
  - 75 (GK-74).
- **Limpeza:** os jogos de teste estão desativados, não apagados. É a regra da desativação lógica (RQ-06). Os códigos são sintéticos.
- **Limpeza no banco (20/12, noite):** o Pedro desativou no Neon (branch de homologação, sem apagar nada) a conta de administrador de teste (id 29) e as contas descartáveis do smoke (`qa-smoke-s5-…@example.com`).
- **Conferência do QA às 22h50, pela API:**
  - o login da conta 29 agora responde 401, e `/administracao` com ela também;
  - o catálogo público continua com 23 jogos;
  - a homologação segue em `a9d397f`.
- A senha da conta de teste foi apagada do ambiente do QA.

## 11\. Matriz da Sprint 5 (QA-R3-035 a 054)

| Situação | Casos | Qtd. |
|---|---|---|
| Aprovados pelo QA na `main` | 035 a 041 | 7 |
| Aprovados pelo validador independente (Wagner) | 042 a 047 | 6 |
| Aprovados: medição do Rodrigo revisada pelo QA (GK-208) | 048 e 049 | 2 |
| Aprovado: smoke executado pelo Rodrigo com o roteiro do QA | 052 | 1 |
| Aprovado: regressão final | 054 | 1 |
| Aprovado com ressalva: vínculos novos ok, histórico da GK-22, GK-51 e GK-196 ausente | 053 | 1 |
| Executado: problema reproduzido (gerou a GK-189) | 050 | 1 |
| Não executado: a GK-189 não foi ajustada (está em "Pronto para a Sprint") | 051 | 1 |

**Q-08: 19 de 20 casos executados.** São 17 aprovados, 1 aprovado com ressalva e 1 que reproduziu o problema. Só o 051 não foi executado.
