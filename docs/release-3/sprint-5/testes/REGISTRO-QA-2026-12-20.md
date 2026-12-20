# Registro de QA — 20/12/2026

## GameKeys \| Release 3 \| Sprint 5 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-195 (GK-222), GK-197 e GK-194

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

O app GitHub for Atlassian foi instalado no Jira e conectado ao repositório `PedroLuvaz/gamekeys-uepb-2026-2` em 20/12. Leitura do campo "Desenvolvimento" pela API do Jira, às 14h55:

| Card | Painel Desenvolvimento |
|---|---|
| GK-21 e GK-50 | 2 PRs mesclados (#106 e #110/#111, que citam as chaves) |
| GK-199 | 2 PRs mesclados |
| GK-180 | 1 PR mesclado |
| GK-195 | 4 commits |
| GK-22, GK-51 e GK-196 | Ainda vazio: a sincronização do histórico não tinha terminado (`isStale`) |

**Teste ao vivo:** este registro foi enviado na branch `docs/GK-197-rastreabilidade-jira-github`, com a chave GK-197 na branch, no commit e no título do PR. O resultado entra na seção 4.

## 4\. Resultado do teste ao vivo

A preencher depois da sincronização.
