<!-- Cópia legível da versão nativa do Drive, 21/12/2026. -->

[Documento no Drive](https://docs.google.com/document/d/1_zLFxqTxFJkimlQasha9gq07ka9gVvY3Zn1Geyss2cY/edit)

# Plano de Qualidade e Testes \- Sprint 5

## GameKeys \| Release 3 \| Sprint 5 (15 a 22/12/2026) \| QA: Pedro Lucas Vaz de Andrade \| Versão 0.1 — 15/12/2026

Situação: **plano preenchido em 15/12/2026; execução em andamento.** O modelo foi preparado pelo Wagner em 13/12. O primeiro PR da sprint é o [\#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) (GK-22 e GK-51), aberto na noite de 15/12 e aguardando a validação independente do Wagner. Resultados, aceites e marcações da DoD só entram com evidência (data, commit, ambiente e link). Os resultados da Sprint 4 aparecem só como referência e estão no [Relatório de QA da Sprint 4](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit). Cards: [GK-195](https://pedrolucas0721.atlassian.net/browse/GK-195) (GK-221 e GK-222) e [GK-196](https://pedrolucas0721.atlassian.net/browse/GK-196).

# 1\. Objetivo, papéis e escopo

**Sprint Goal (Jira):** "Concluir a administração de jogos e chaves com segurança por perfil e cadastro em lote atômico, medir o driver de confiabilidade e preparar o fechamento verificável da Release 3, com QA independente, documentos, Release Notes no Jira e rastreabilidade automática de commits e PRs no GitHub."
**Objetivo de qualidade:** comprovar que:

* só administradores cadastram, editam e desativam jogos e cadastram chaves;
* o lote de chaves é gravado inteiro ou não é gravado, sem chave repetida e com a linha do problema;
* desativar um jogo não apaga os pedidos antigos;
* o driver DA-CON-I3-02 (GK-74) é medido de forma independente;
* a compra da R2 e as entregas da Sprint 4 continuam funcionando (regressão e smoke).

**Regra de independência:** quem implementa não valida a própria entrega.

| Entrega | Implementa | Validação independente | Aceite |
| :---- | :---- | :---- | :---- |
| [GK-21](https://pedrolucas0721.atlassian.net/browse/GK-21) Jogos (GK-198, GK-199) | Wagner | Pedro (GK-200) | Rodrigo (PO), após QA |
| [GK-50](https://pedrolucas0721.atlassian.net/browse/GK-50) Rotas admin por perfil (GK-201) | Wagner | Pedro (GK-202) | Rodrigo (PO), após QA |
| [GK-22](https://pedrolucas0721.atlassian.net/browse/GK-22) Interface do lote (GK-203) | Pedro | Wagner (GK-204) | Rodrigo (PO), após validação |
| [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51) Lote atômico (GK-205) | Pedro | Wagner (GK-206) | Rodrigo (PO), após validação |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) Medição do driver (GK-207) | Rodrigo | Pedro (GK-208) | Rodrigo (PO), após revisão |
| [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) Triagem do pagamento mobile | Rodrigo | Pedro | Rodrigo (PO), após QA |
| [GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194) Pipeline e homologação | Rodrigo | Pedro (smoke) | Rodrigo (PO), após smoke |
| [GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197) Jira–GitHub e Release Notes | Rodrigo | Pedro | Rodrigo (PO), após validação |

**Atenção:** na GK-74 o Rodrigo é ao mesmo tempo quem mede e o PO. A revisão independente das evidências é do Pedro (GK-208), mas o Pedro implementou a GK-51. Por isso a GK-208 confere só o protocolo, o commit, o ambiente, os tempos e as contagens da medição, sem revalidar a implementação.
**Fora do escopo:** pagamento real, reembolso, cadastro de clientes pelo administrador e nova sessão de usabilidade (a Q-05 da R3 já foi medida na Sprint 4).

# 2\. Metas da planilha oficial e forma de comprovar

As metas Q-01 a Q-15 do [Plano de Qualidade](https://drive.google.com/file/d/1oFIoArPRYugK9tnwQFsLC75rlv7r4TiK/view) não mudam. A coluna de referência traz o fechamento da Sprint 4; a Sprint 5 é medida à parte.

| ID | Meta | Referência (Sprint 4\) | Como comprovar na Sprint 5 |
| :---- | :---- | :---- | :---- |
| Q-01 Senhas protegidas | 100% | 18/18 execuções do CI com testes de senha verdes | Mesmos testes no CI. Nenhuma rota nova devolve senha\_hash (conferir no OpenAPI) |
| Q-02 Controle de acesso | 100% das rotas | 12/12 rotas com token no inventário | Inventário GK-49 com as rotas novas de jogos e de lote. Matriz visitante × cliente × administrador em cada rota nova (S5-02) |
| Q-03 Chave única por pedido | 0 duplicações | 0 (100×20 no CI e SQL) | 100×20 no CI. Consulta SQL de chave em mais de um pedido depois dos lotes. codigo único no lote (S5-04) |
| Q-04 Tratamento de erros | 100% dos fluxos | Rollback do cancelamento com falha injetada | Rollback do lote com falha injetada (S5-05) e erro tratado ao editar ou desativar jogo (S5-01) |
| Q-05 Usabilidade compra | ≥ 4/5 em ≤ 5 min | 4/5, conforme a planilha do aplicador (GK-175) | Não é remedida na Sprint 5\. Se a GK-189 mudar a tela de pagamento, reteste da tarefa no celular (S5-07) |
| Q-06 Mensagens claras | 100% | 12/12 nas telas da Sprint 4 | Mensagens das telas novas (lote e jogos), inclusive com a API fora do ar, sem texto técnico |
| Q-07 Bugs críticos/altos | 0 no fechamento | 0 (GK-189 média) | Filtro de bugs do Jira no fechamento de 22/12 |
| Q-08 Casos executados | 100% | 34/34 | Casos QA-R3-035 a 054 desta matriz executados e aprovados |
| Q-09 Critérios Gherkin | 100% | 6/8 | Conferir o Gherkin das histórias da Sprint 5 antes de validar. GK-22 já tem a regra do PO de 13/12; GK-50 e GK-51 ainda têm itens da DoR desmarcados no Jira |
| Q-10 Mudanças no escopo | ≤ 20% | 0% | Relatório da Sprint 5 no Jira (medição do SM) |
| Q-11 Revisão de código | 100% dos PRs | 17/17 | PRs mesclados na main de 15 a 22/12 com aprovação de outro integrante |
| Q-12 Estabilidade CI main | ≥ 90% | 18/18 (100%) | Execuções do ci.yml na main de 15 a 22/12 |
| Q-13 Previsibilidade | ≤ 20% desvio | 0% (32/32 SP) | 33 SP planejados × concluídos (medição do SM) |
| Q-14 Erros Ruff na main | 0 | 0 | ruff check e ruff format \--check no CI |
| Q-15 README e docs | 100% checklist | 4/5 (faltavam 2 xlsx no Drive) | Contratos das rotas novas em docs/tecnico/api/, README, 0 links quebrados, Drive e Git iguais |

# 3\. Matriz de testes e rastreabilidade (QA)

Os grupos S5-01 a S5-08 são os do modelo. Cada grupo foi dividido em casos numerados, continuando a numeração da R3 (a Sprint 4 terminou no QA-R3-034).

| Caso | Grupo / história | Cenário | Resultado esperado | Tipo | Valida |
| :---- | :---- | :---- | :---- | :---- | :---- |
| QA-R3-035 | S5-01 / GK-21 | Administrador cadastra jogo com dados válidos | Jogo salvo e visível no catálogo público, com preço, gênero e plataforma corretos | API \+ UI | Pedro (GK-200) |
| QA-R3-036 | S5-01 / GK-21 | Cadastro com dado inválido (nome vazio, preço negativo, classificação fora da lista) | 422 com mensagem em português; nada gravado | API \+ UI | Pedro (GK-200) |
| QA-R3-037 | S5-01 / GK-21 | Administrador edita nome e preço | Catálogo mostra o novo valor; pedidos antigos mantêm o preço gravado na compra | API \+ banco | Pedro (GK-200) |
| QA-R3-038 | S5-01 / GK-21 | Desativar jogo que já tem pedidos (cenário 2\) | Jogo some do catálogo, não é apagado e continua nos pedidos e na biblioteca de quem comprou | API \+ banco \+ UI | Pedro (GK-200) |
| QA-R3-039 | S5-02 / GK-50 | Cada rota nova de administração sem token, com token vencido ou adulterado | 401 em todas; nada gravado | API | Pedro (GK-202) |
| QA-R3-040 | S5-02 / GK-50 | Cada rota nova chamada por cliente | 403 "Esta área é exclusiva de administradores."; nada gravado | API | Pedro (GK-202) |
| QA-R3-041 | S5-02 / GK-50 | Cada rota nova chamada por administrador; perfil rebaixado no meio da sessão | 2xx para administrador; 403 logo depois de rebaixar no banco | API \+ banco | Pedro (GK-202) |
| QA-R3-042 | S5-03 / GK-22 | Colar 3 chaves novas, uma por linha, e enviar | Mensagem com 3 cadastradas e o estoque atual; campo limpo | UI | Wagner (GK-204) |
| QA-R3-043 | S5-03 / GK-22 | Enviar sem jogo ou sem chaves; linhas em branco no meio | Tela avisa sem chamar a API; linhas em branco não contam | UI | Wagner (GK-204) |
| QA-R3-044 | S5-04 / GK-51 | Lote com chave repetida no próprio lote | 409; linha apontada; nada gravado; estoque igual | API \+ banco \+ UI | Wagner (GK-206) |
| QA-R3-045 | S5-04 / GK-51 | Lote com chave já cadastrada (inclusive de outro jogo) | 409; linha apontada; nada gravado; texto mantido na tela | API \+ banco \+ UI | Wagner (GK-206) |
| QA-R3-046 | S5-05 / GK-51 | Falha forçada no meio da gravação | 503 em português; 0 chaves do lote; estoque igual; reenvio grava tudo | Banco (gatilho temporário) | Wagner (GK-206) |
| QA-R3-047 | S5-05 / GK-51 | Dois lotes ao mesmo tempo com uma chave em comum | Só um grava; o outro recebe 409; chave existe uma vez | API concorrente \+ SQL | Wagner (GK-206) |
| QA-R3-048 | S5-06 / GK-74 | 500 chaves, linha 250 já existente (cenário do driver) | 0 inserções, estoque inalterado, linha 250 na mensagem, resposta em até 5 s | Medição (Rodrigo) | Pedro (GK-208) revisa |
| QA-R3-049 | S5-06 / GK-74 | Controle: 500 chaves distintas | 500 gravadas, estoque \+500, em até 5 s | Medição (Rodrigo) | Pedro (GK-208) revisa |
| QA-R3-050 | S5-07 / GK-189 | Reproduzir o checkout no Android (360 px) até "Confirmar pagamento" | Botão visível e identificado sem rolagem confusa; resultado registrado com aparelho, largura e passos | UI mobile | Pedro |
| QA-R3-051 | S5-07 / GK-189 | Se houver ajuste: reteste da compra no celular e regressão do checkout | Pagamento concluído sem ajuda; testes de checkout verdes | UI \+ CI | Pedro |
| QA-R3-052 | S5-08 / GK-194 | Smoke da homologação na versão final da Sprint 5 | Fluxo publicado (catálogo, compra, biblioteca, cancelamento, lote e jogos) responde; versão conferida em /saude/versao | Homologação | Pedro |
| QA-R3-053 | S5-08 / GK-197 | Rastreabilidade Jira–GitHub | Painel "Desenvolvimento" das histórias da Sprint 5 mostra branch, commits e PR | Jira | Pedro |
| QA-R3-054 | Regressão | Suíte completa, protocolo GK-70, 100×20 e mensagens das telas da Sprint 4 | Tudo verde, sem falha nova da R1 a R3 | CI \+ local | Pedro |

# 4\. Riscos da Release 3 e como vamos tratar

Fórmula da [Análise de Riscos baseada em defeitos](https://drive.google.com/file/d/1-V-hE9YR3ZEPaU3jr15yCcHHMzlV64ej/view): **Risco \= (6 − P) × S**; de 6 a 12, Mitigar; de 15 a 25, Evitar.

| ID | Atributo (dono, palavra guia) | Defeito | P | S | Risco | Estratégia | Tratamento na Sprint 5 | Sprint | Cards | Casos |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| RQ-02 | Segurança (Rodrigo I3, "Mais tarde") | Token vencido aceito ou cliente em função de administrador | 3 | 4 | 12 | Mitigar | Rotas novas de jogos e chaves com a dependência administrador\_atual, no inventário GK-49 e na matriz 401/403/2xx | 5 | GK-50, GK-21, GK-22 | 039 a 041 |
| RQ-04 | Confiabilidade (Rodrigo I3, "Parte de") | Lote de chaves gravado pela metade ou com chave repetida | 3 | 3 | 9 | Mitigar | Transação única, codigo único no banco, recusa integral com a linha, falha injetada e medição do driver | 5 | GK-51, GK-22, GK-74 | 044 a 049 |
| RQ-05 | Usabilidade (Pedro I1, "Menos") | Cliente não conclui a compra (pagamento no celular) | 3 | 3 | 9 | Mitigar | Reproduzir a GK-189 e retestar se houver ajuste | 5 | GK-189 | 050 e 051 |
| RQ-06 | Confiabilidade (proposta do QA, "Nenhum") | Desativar jogo apagar ou esconder pedidos e chaves já vendidos | 2 | 4 | 16 | Evitar | Desativação lógica (ativo \= false), sem delete; conferir pedidos, histórico e biblioteca depois de desativar | 5 | GK-21 | 038 |
| RQ-07 | Segurança (proposta do QA, "Mais") | Rota administrativa nova esquecida fora do inventário de titularidade | 3 | 4 | 12 | Mitigar | O teste do inventário falha se rota com token não estiver listada; o QA confere o OpenAPI no fim da sprint | 5 | GK-50 | 039 a 041 e 054 |

**RQ-06 e RQ-07 são propostas do QA.** Entram na Análise de Riscos só depois de aprovadas pela equipe.

# 5\. Conferência da DoD pelo QA

Para cada história da Sprint 5, o QA confere com evidência:

* critérios de aceite;
* testes escritos e passando;
* PR aprovado por outro integrante;
* CI verde no commit integrado;
* contrato em docs/tecnico/api/;
* homologação no smoke final;
* aceite do PO no card.

Nenhuma caixa é marcada por promessa ou com resultado de outra versão. A conferência fica em DoD-Sprint-5-QA.md, no mesmo formato da Sprint 4\.
**Autoria:** a GK-22 e a GK-51 são do Pedro. A DoD delas é conferida com a validação do Wagner (GK-204 e GK-206), e o QA não marca "validado pelo QA" na própria entrega.

# 6\. Modelo curto de bug e parecer de QA

**BUG:**

* título \[BUG\] ...;
* US relacionada, release e sprint;
* ambiente e commit;
* severidade (Crítica, Alta, Média ou Baixa);
* passos, esperado e obtido;
* evidência, responsável e reteste.

Só se registra como falha técnica o que for **reproduzido** com ambiente, versão, passos, esperado e obtido. A GK-189 começa como investigação.
**Parecer no Jira:** "GK-NN: casos QA-R3-xxx a yyy executados no commit abc1234 em \[ambiente\]; \[n/n\] aprovados; evidência \[link\]. Pendente: \[...\]." O aceite de negócio é do PO, em comentário separado.

# 7\. Evidências e pendências (15/12/2026)

**Executado:**

* **GK-22 e GK-51 (PR \#104, 53f102b, 15/12):** autoverificação do autor, que **não conta como validação independente**:
  * 428 testes do backend aprovados, 17 novos;
  * o cenário do driver passou localmente: 500 chaves, linha 250 já existente, 0 gravadas, abaixo de 5 s;
  * verificação de ponta a ponta no navegador: 11 de 11;
  * a validação dos casos 042 a 047 é do Wagner.

**Pendente:**

* GK-21 e GK-50. API e interface integradas pelos PRs \#106, \#108 e \#104. O QA aprovou sete casos da API/autorização e 21 verificações da tela em ambiente local; a GK-201 foi concluída na versão definitiva. Faltam a conferência dos fluxos administrativos com conta de teste na homologação (GK-200/GK-202) e os aceites do PO.
* GK-74: a versão definitiva entrou na main pelo PR \#104. A medição formal do Rodrigo (GK-207) está liberada; revisão a cargo de Pedro (GK-208).
* GK-189: reprodução no celular.
* GK-194: smoke da versão final.
* GK-197: integração Jira–GitHub. Em 11/12, o campo Desenvolvimento das histórias estava vazio.

## Roteiro da validação independente do lote

**Pré-requisito**. Confirmar no Jira o PR, o SHA e a rota que serão validados. O [PR \#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) está em 53f102b. A [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51?focusedCommentId=10703) cita 4ec3ca3 ainda local. Usar ambiente local isolado com PostgreSQL, jogo de teste, conta administrativa e códigos fictícios.
[**GK-204**](https://pedrolucas0721.atlassian.net/browse/GK-204) · Casos QA-R3-042 e QA-R3-043. Enviar três chaves inéditas pela interface. Conferir a confirmação de três chaves, o estoque anterior \+3 e o campo limpo. Tentar enviar sem jogo ou sem chaves e conferir que a interface bloqueia o envio. Linhas em branco não contam como chaves.
**GK-204 e [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206)** · Casos QA-R3-044 e QA-R3-045. Repetir uma chave no próprio lote e, em outra execução, usar uma chave já cadastrada, inclusive em outro jogo. Conferir o HTTP 409, as linhas apontadas, a preservação do texto na interface, zero chaves novas e estoque inalterado.
[**GK-206**](https://pedrolucas0721.atlassian.net/browse/GK-206) · Casos QA-R3-046 e QA-R3-047. Na base isolada, simular uma falha controlada durante a gravação e conferir o HTTP 503, zero novas chaves e estoque inalterado. Remover a condição de falha e verificar que o reenvio grava o lote inteiro uma vez. Enviar dois lotes concorrentes com uma chave em comum. Um deve gravar inteiro e o outro deve receber 409 sem gravar nenhuma linha.
**Evidência por caso**. Registrar data, ambiente, SHA, resultado e status HTTP quando houver chamada. Anotar as contagens de chaves e de estoque antes e depois, além da linha apontada nas duplicidades. Anexar registros sem tokens ou códigos de chave e limpar os dados de teste ao final.
**Situação em 16/12/2026**. Roteiro preparado. A execução independente ainda depende da confirmação da versão.

## Validação independente preliminar em 17/12/2026

**Versão e ambiente**. [PR \#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) no commit 53f102b, rota /administracao/jogos/{jogo\_id}/chaves/lote. Interface, API e PostgreSQL 18.7 executados localmente com base descartável. Quatro cenários passaram no navegador e dois pela API, com contagem conferida diretamente no banco.
**QA-R3-042**. Lote válido retornou HTTP 201\. Três chaves cadastradas, estoque de 0 para 3 e campo limpo.
**QA-R3-043**. A interface bloqueou o envio sem jogo e sem chaves. Com linhas em branco entre as chaves, gravou só as duas entradas válidas. Estoque de 0 para 2\.
**QA-R3-044**. Duplicidade no próprio lote retornou HTTP 409, indicou a linha 4 e manteve o texto para correção. Contagem e estoque permaneceram em 1\.
**QA-R3-045**. Chave já cadastrada em outro jogo retornou HTTP 409, indicou a linha 2 e manteve o texto. As contagens e os estoques do jogo selecionado e do outro jogo permaneceram em 1\.
**QA-R3-046**. Falha controlada retornou HTTP 503, com uma chave e estoque 1 antes e depois. Retirada a condição de falha, o reenvio retornou HTTP 201 e o saldo passou a 4\. Nova repetição foi recusada.
**QA-R3-047**. Dos dois envios concorrentes com uma chave em comum, um retornou HTTP 201 e gravou três chaves. O outro retornou HTTP 409 e gravou zero. A chave comum apareceu uma vez no banco.
**Regressão do backend**. Os 14 testes específicos do lote passaram. A suíte completa teve 427 de 428 aprovados por execução, com falhas de comparação de horário em cancelamento e pagamento em execuções diferentes. A falha de horário em pagamento também ocorreu na base anterior ao PR, commit [245b133](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/245b1333bef7b266f3907eb1c374055aa54d68c5).
**Encaminhamento**. Resultados registrados na [GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204) e na [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) para o commit publicado. Aguardar a confirmação da versão definitiva do lote e repetir os casos se o SHA ou a rota mudar.

## Validação definitiva do lote em 18/12/2026

**Versão e ambiente.** Main no SHA 22d798a5cb086b81f08596405555bf9f34905d11, PR \#104 integrado com a revisão 5180eba; rota POST /administracao/jogos/{jogo\_id}/chaves/lote confirmada na GK-51. PostgreSQL 18.7, API e interface reais em ambiente local isolado. Base e dados fictícios removidos ao término.
**QA-R3-042 e QA-R3-043.** Lote válido gravou três chaves (HTTP 201), estoque de 0 para 3 no banco e na listagem administrativa sem recarregar a página, campo limpo. A interface impediu chamadas sem jogo ou chaves. Depois da correção, as linhas em branco foram ignoradas e duas chaves foram gravadas (0 para 2).
**QA-R3-044 e QA-R3-045.** Duplicidade interna e duplicidade com chave de outro jogo retornaram HTTP 409, indicando respectivamente linhas 4 e 2\. Texto preservado, zero novas chaves e contagem/estoque iguais a 1 em cada jogo de teste, inclusive o jogo que já possuía a chave.
**QA-R3-046 e QA-R3-047.** Falha injetada na segunda inserção retornou HTTP 503, com chaves e estoque preservados em 1\. Reenvio após remover a falha retornou 201 e elevou ambos para 4; repetição retornou 409\. Nos lotes concorrentes, um retornou 201 e gravou três chaves, outro retornou 409 e gravou zero. A chave comum existiu uma única vez.
**Integração da interface (GK-204).** Cadastro, edição e desativação de jogo atualizaram o seletor do lote sem recarregar a página e preservaram o rascunho de chaves. O jogo deixou a lista de opções e permaneceu desativado no banco. A listagem administrativa também refletiu o estoque novo imediatamente após o lote.
**Proteção das rotas (GK-201).** Seis rotas administrativas verificadas com cinco perfis/condições de sessão: 18 respostas 401 (token ausente, inválido e expirado), seis 403 (cliente) e seis 2xx (administrador), totalizando 30 chamadas. Nenhuma chamada negada alterou o banco. Esta é a verificação da implementação; a validação independente GK-202 permanece com Pedro.
**Resultado.** 6/6 casos do lote aprovados (QA-R3-042 a 047), 5/5 cenários de navegador incluindo sincronização, 19/19 testes de regressão focada do backend, e compilação do frontend aprovada. Na primeira execução, a captura opcional do Cypress excedeu o tempo limite após as asserções; as execuções seguintes confirmaram os casos, com a última concluída sem falhas.
**Encaminhamento.** GK-201, GK-204 e GK-206 concluídas no Jira. Parecer independente favorável à GK-22 e GK-51. Aceites de negócio por Rodrigo e conferência administrativa de GK-200/GK-202 seguem com os responsáveis. A medição formal de GK-74 está liberada na versão integrada.
Evidências: [PR \#104 integrado](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) · [CI na main (50387161651)](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651) · [Homologação (50387717006)](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387717006) · [GK-201](https://pedrolucas0721.atlassian.net/browse/GK-201) · [GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204) · [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206).

# 8\. Cronograma de trabalho e ponto de controle

| Data | Atividade de QA |
| :---- | :---- |
| 15/12 (seg) | Planning (modelo do plano preparado pelo Wagner em 13/12); plano e matriz preenchidos; PR \#104 (GK-22/GK-51) aberto à noite |
| 16/12 (ter) | Revisão do plano e validação da GK-22/GK-51 pelo Wagner (casos 042 a 047\) |
| 17/12 (qua) | Validar GK-21 e GK-50 assim que os PRs chegarem (casos 035 a 041); reproduzir a GK-189 (050) |
| 18/12 (qui) | Ponto de controle: situação da matriz, Q-11 e Q-12 parciais, bugs abertos |
| 19/12 (sex) | Revisar a medição do driver GK-74 (048 e 049); rastreabilidade Jira–GitHub (053) |
| 21/12 (dom) | Regressão completa (054) e smoke da homologação na versão final (052) |
| 22/12 (seg) | Review: parecer de QA da Sprint 5 e Relatório Final de Qualidade da R3 (GK-196) |

Regra combinada na Retrospectiva da Sprint 4: QA e aceite do PO em até dois dias úteis depois de cada merge.

# 9\. Fontes e links oficiais

* [Jira, Sprint 5](https://pedrolucas0721.atlassian.net/issues/?jql=project%20%3D%20GK%20AND%20sprint%20%3D%2040%20ORDER%20BY%20key) (id 40\)
* [Plano de Qualidade e Testes R3](https://docs.google.com/document/d/1mDdxtrJHCuWBl0R0OGmVV3VwQGZiLs9ScUxhb2EYeUE/edit) e [Acompanhamento QA R3](https://docs.google.com/spreadsheets/d/14KzBixl4VSOzBkbSITEfVc2ihrQ2HK34rmzvcPPHFSg/edit)
* [Relatório de QA da Sprint 4](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit)
* [Relatório Final de Qualidade R3](https://docs.google.com/document/d/1AijEOQyVUvwiC8FRqtbWKpK47e4KmJFb8jdroDj5x-4/edit) (GK-196)
* [Protocolo do lote atômico GK-74](https://docs.google.com/document/d/1B996g5vDRLbsYpT43BOx8P3Rt90QYOFNH1TP_t4kifM/edit)
* [Contrato GK-22 e GK-51](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/feature/GK-51-GK-22-chaves-em-lote/docs/tecnico/api/GK-22-GK-51-chaves-em-lote.md) (branch do PR \#104)
* [Análise de Riscos baseada em defeitos](https://drive.google.com/file/d/1-V-hE9YR3ZEPaU3jr15yCcHHMzlV64ej/view) e [DoD Sprint e Release](https://docs.google.com/spreadsheets/d/1Mr-6oT0po8POyaRGD75hCEQjqA-TzI4Q/edit)
* [Pasta Sprint 5 no Drive](https://drive.google.com/drive/folders/1oVCDWW1cuWwKn5j5KKDoTU6oa6TpCbiJ)
