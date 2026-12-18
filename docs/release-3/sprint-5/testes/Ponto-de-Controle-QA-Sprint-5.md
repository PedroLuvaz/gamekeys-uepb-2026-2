# Ponto de controle de QA — Sprint 5

## GameKeys \| Release 3 \| Sprint 5 (15 a 22/12/2026) \| QA: Pedro Lucas Vaz de Andrade \| Para 18/12/2026 (corte de 17/12, 23h)

O cronograma do [Plano de QA da Sprint 5](Plano-QA-Sprint-5.md), seção 8, marca este ponto de controle para 18/12. Os números abaixo valem para o corte de 17/12 às 23h (Fortaleza). As evidências estão nos registros de [15/12](REGISTRO-QA-2026-12-15.md) e [17/12](REGISTRO-QA-2026-12-17.md), na [conferência da DoD](DoD-Sprint-5-QA.md) e na [planilha de acompanhamento](https://docs.google.com/spreadsheets/d/14KzBixl4VSOzBkbSITEfVc2ihrQ2HK34rmzvcPPHFSg/edit).

## 1\. Versão integrada

- **`main` em `8a0f516`**: PR #106 (GK-21 e GK-50) às 9h57 e PR #108 (GK-199) às 22h09 de 17/12, os dois aprovados pelo QA. CI e homologação verdes nesse commit.
- **Homologação:** API e site em `8a0f516`. Foi conferida só com leitura.
- **Em aberto:** #104 (GK-22 e GK-51), já com a `main` atual e CI verde, aguardando a validação do Wagner. Também #105 (QA), #107 (vídeo do login) e os documentos da Sprint 4 (#101, #102 e #103).

## 2\. Matriz QA-R3-035 a 054 (20 casos)

| Situação | Casos | Qtd. |
|---|---|---|
| Aprovados na `main`; falta o fluxo de administrador na homologação | 035 a 038 (GK-21, API e tela) | 4 |
| Aprovados na `main`; na homologação só o 401 foi conferido | 039 a 041 (GK-50) | 3 |
| Executado: problema reproduzido | 050 (GK-189) | 1 |
| Aguardando a validação do Wagner no #104 | 042 a 047 (GK-22 e GK-51) | 6 |
| Aguardando a medição do Rodrigo (depende do #104 na `main`) | 048 e 049 (GK-74) | 2 |
| Aguardando o ajuste da GK-189 | 051 | 1 |
| Previstos para 21/12 | 052 (smoke) e 054 (regressão; prévia verde em `8a0f516`) | 2 |
| Bloqueado: integração Jira–GitHub inativa | 053 (GK-197) | 1 |

**Q-08 parcial: 8 de 20** casos executados pelo QA (035 a 041 e 050). Faltam 12, e 10 deles dependem de outra pessoa.

## 3\. Indicadores (parciais)

| ID | Situação em 17/12 |
|---|---|
| Q-01 | Testes de senha verdes no CI da `main` `8a0f516` |
| Q-02 | As 5 rotas de jogos estão na `main` e no inventário GK-49, com a matriz 401/403/administrador aprovada. A rota do lote está no #104 |
| Q-03 | GK-129 (100×20) e GK-128 verdes na `main` (local, 423/423) |
| Q-04 | Erros de jogos tratados (409, 422, 404 e 503). O rollback do lote está testado no #104 e espera validação |
| Q-05 | Não é remedida na Sprint 5 (referência: 4/5 na Sprint 4) |
| Q-06 | Tela de jogos com 9/9 mensagens quando a API falha, com as ressalvas O-1 e O-4. A tela do lote é conferida pelo Wagner |
| Q-07 | 0 bugs críticos ou altos |
| Q-08 | 8/20 |
| Q-09 | GK-50 e GK-51 ainda têm itens da DoR desmarcados no Jira (estimativa e "cabe na sprint") |
| Q-10 e Q-13 | Medição do SM |
| Q-11 | 2/2 PRs da sprint mesclados com aprovação de outro integrante (#106 e #108) |
| Q-12 | 2/2 execuções do CI na `main` verdes (`fa040e3` e `8a0f516`) |
| Q-14 | 0 erros de Ruff na `main` |
| Q-15 | Contrato da GK-21/GK-50 na `main`. Contrato e README do lote no #104 |

## 4\. Bugs e observações abertos

| Item | Severidade | Situação | Responsável |
|---|---|---|---|
| [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189): botão de pagamento abaixo da dobra no celular | Média (usabilidade) | Reproduzido em 15/12. Card em "Pronto para a Sprint" | Rodrigo |
| O-1: nome de jogo inválido mostra a mensagem do cadastro de cliente (2 a 120) | Baixa | Na API. Pela tela não aparece (campo limitado a 150) | Wagner |
| O-2: o pedido antigo mostra o nome novo do jogo depois da edição | Decisão do PO | O preço é mantido, como pede a GK-21 | Rodrigo (PO) |
| O-3: o carrinho não avisa antes que um jogo foi desativado | Baixa | A reserva recusa com mensagem clara | PO decide |
| O-4: formulário de jogo sem `noValidate` (mensagem do navegador quando vazio) | Baixa | Na tela | Wagner |

Nenhuma observação bloqueia os critérios de aceite. **Decisão de 18/12:** a O-1 e a O-4 ficam como observações, sem card de Bug. Se forem corrigidas até 22/12, entram como resolvidas. Se não, entram no relatório final como melhoria para a próxima release.

## 5\. Riscos

| ID | Situação |
|---|---|
| RQ-02 | Mitigado na `main` para as rotas de jogos. O lote fica coberto quando o #104 entrar |
| RQ-04 | Implementado no #104. Faltam a validação do Wagner e a medição da GK-74 |
| RQ-05 | GK-189 reproduzida e sem ajuste. Prazo apertado para o reteste até 21/12 |
| RQ-06 (proposta) | QA-R3-038 aprovado na API e na tela: desativação lógica, pedidos preservados |
| RQ-07 (proposta) | Inventário GK-49 cobre todas as rotas novas |

## 6\. Bloqueios e pedidos

| Pedido | Para quem | Por quê |
|---|---|---|
| Validar o #104 (GK-204 e GK-206) e aprovar | Wagner | Libera o merge, a medição da GK-74 e 6 casos da matriz |
| Conta de administrador de teste na homologação | Rodrigo | Fecha a GK-200 (fluxos de administrador) e o smoke 052 |
| Medir a GK-74 (GK-207) depois do #104 na `main` | Rodrigo | O QA confere em seguida com o roteiro pronto (GK-208) |
| Ativar a integração Jira–GitHub (GK-197) | Rodrigo | Caso 053. Hoje o campo "Desenvolvimento" está vazio |
| Ajustar a GK-189 | Rodrigo | Caso 051 e risco RQ-05 |
| ~~Decidir sobre o comentário de 16/12 na GK-51~~ | Pedro | **Resolvido em 18/12:** a GK-51 voltou para "Em revisão" com o PR #104 |
| Revisar os PRs abertos (#101 a #105 e #107) | Equipe | Q-11 e fechamento da Sprint 4 |

## 7\. Próximos passos do QA

| Data | Atividade |
|---|---|
| 18/12 | Apresentar este ponto de controle. Repetir os casos do lote na `main` assim que o #104 entrar |
| 19/12 | Revisar a medição da GK-74 (GK-208). Checar a rastreabilidade (053) se a integração estiver ativa |
| 20/12 | Fluxos de administrador na homologação, se a conta estiver disponível. Reteste da GK-189 (051), se houver ajuste |
| 21/12 | Regressão completa (054) e smoke da homologação (052) na versão final |
| 22/12 | Parecer de QA, DoD final e Relatório Final de Qualidade R3 (GK-196) |
