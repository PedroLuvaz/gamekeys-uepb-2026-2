# Acompanhamento de riscos da Sprint 4

Responsável: Wagner Tiburcio da Silva Junior (Scrum Master da R3).
Corte parcial: 03/12/2026, 10h24, America/Fortaleza. Cards: GK-152 e GK-181.

O acompanhamento está publicado na seção 5 do
[documento vigente da Sprint 4](https://docs.google.com/document/d/1dnJtUIsGdtrfEzQE59f_-gBvbER_oQbhG32hsmRUJ7w/edit).
Este adendo complementa o
[Registro de Riscos](https://docs.google.com/document/d/1oSEonzAulY87ssaz6TzGdNFTCswyxCbSTtn1_LtVj8g/edit)
e a [Análise de Riscos Baseada em Defeitos](https://drive.google.com/file/d/1-V-hE9YR3ZEPaU3jr15yCcHHMzlV64ej/view).
A conexão disponível tem leitura do Registro central; a publicação desse adendo
naquele arquivo depende de acesso de edição. O conteúdo está pronto para inclusão,
preservando o registro histórico e as classificações existentes.

## Situação e ações

A disponibilidade flexível é uma condição de planejamento confirmada, sem carga
horária fixa. As duas ocorrências técnicas locais abaixo tiveram contorno em
02/12. Em complemento ao corte numérico de 10h24, foi registrado o impedimento
documental I-S4-01 em 03/12: a publicação no Registro central está bloqueada por
falta de acesso de edição. O acompanhamento da sprint continua disponível.

| Impedimento | Abertura | Responsável | Ação e marco | Situação |
| --- | --- | --- | --- | --- |
| I-S4-01 — edição do Registro central recusada pelo Drive | 03/12/2026 | Wagner (SM), encaminhamento ao proprietário do arquivo | Obter edição e incluir este adendo antes da consolidação final da sprint. | Aberto; sem data de resolução. |

| Referência | Situação observada e evidência | Ação e responsável | Marco de conferência |
| --- | --- | --- | --- |
| R01 — disponibilidade | Escopo confirmado de 32 pontos: Wagner 11, Rodrigo 11 e Pedro 10; execução conforme disponibilidade individual. | Wagner acompanha avanço e capacidade na GK-150/GK-152 e redistribui apenas atraso efetivamente identificado. | Próximo ponto de controle; sem horário fixo combinado. |
| R05 — Jira e aceite | GK-19/GK-23 estão Em revisão, somando 5 pontos; a conclusão técnica não substitui a DoD. Nenhum card em execução está sem atualização por mais de três dias no corte. | Wagner acompanha o quadro; Pedro valida como QA e Rodrigo registra os aceites como PO. | A cada mudança verificável; fechamento na Review prevista para 10/12. |
| R08 — ambiente local | Em 02/12, o binário local do Cypress estava ausente. O CI executou os cenários de interface e integração e publicou os relatórios dos PRs #83–#85 no mesmo dia. | Manter a execução reproduzível no CI, com artefatos por commit. Wagner registra as evidências; Rodrigo acompanha o ambiente. | Cada PR. A limitação local continua identificada. |
| R10 — integração | Em 02/12 houve conflitos de imports e README ao combinar localmente #82 com #83–#85. A cópia `187f291` preservou as rotas de administração e biblioteca; 22 testes direcionados passaram. | Rodrigo e os autores conferem a ordem #83 → #84 → #85, a integração com #82 e os checks do resultado final. | Antes do merge definitivo e da homologação. |
| Segurança I2 — titularidade | A matriz de defeitos liga este risco a GK-17/GK-49. Na combinação local com o protocolo GK-70, 20 controles passaram: 4/4 acessos cruzados recusados com 404 e zero vazamentos. | Pedro revisa o protocolo na GK-163 e a proteção integrada; Wagner acompanha a GK-174. Rodrigo aceita após a validação. | Versão definitivamente integrada, antes do aceite. |
| Segurança I3 — perfil e sessão | GK-19/PR #83 confere o usuário ativo e o perfil atual no banco; cliente recebe 403 e sessão inválida recebe 401. O CI está verde, com revisão e GK-161 ainda no fluxo de fechamento. | Wagner mantém a dependência reutilizável de autorização; Pedro valida. Rodrigo acompanha sua aplicação nos próximos endpoints administrativos. | GK-161 e cada nova rota administrativa. |

R01/R05/R08/R10 são as referências do Registro de Riscos. Segurança I2/I3 são
referências da matriz de defeitos, sem criar novos números para os dez riscos
históricos. As escalas são distintas: o Registro usa P × I em escala de 1 a 3;
a matriz usa (6 − P) × S em escala de 1 a 5. Este corte registra tratamento e
evidência, preservando probabilidades, impactos, fórmulas e históricos.

## Ocorrências técnicas locais

| Abertura | Ocorrência | Contorno e evidência | Data do contorno | Tempo observável |
| --- | --- | --- | --- | --- |
| 02/12/2026 | Cypress sem binário nesta máquina | Execução dos cenários no CI e conferência dos artefatos; relatórios em #83–#85. | 02/12/2026 | Mesmo dia; não foi medido em minutos. |
| 02/12/2026 | Conflitos da combinação local entre as entregas | Imports e README conciliados na cópia de teste `187f291`; protocolo completo e regressão direcionada aprovados. | 02/12/2026 | Mesmo dia; integração definitiva continua no fluxo dos PRs. |

## Melhorias da retrospectiva anterior — GK-182

Fonte: [Retrospectiva da Sprint 3, seção 3](https://docs.google.com/document/d/1bb2QoZqK2gICaA3sgv0O6bkjFgrjSicQrlgVzDwDs8M/edit).

| Proposta preservada | Responsáveis previstos na fonte | Situação em 03/12 |
| --- | --- | --- |
| Validar QA e aceitar PO em até dois dias úteis após merge. | Pedro (QA), Rodrigo (PO); Wagner acompanha. | Levar à decisão da equipe. Os PRs ainda abertos não permitem medir cumprimento pós-merge. |
| Concentrar alterações de publicação na primeira metade da sprint e ensaiar antes da Review. | Rodrigo (DevOps). | Levar à decisão da equipe. O ajuste do CI no #85 ocorreu em 02/12, mas não comprova adoção coletiva da proposta. |
| Atualizar o Drive antes da cópia do Git. | Wagner (SM). | Fluxo aplicado na Planning e neste acompanhamento. A aplicação documental não é apresentada como confirmação coletiva da proposta. |

As propostas ficam preparadas para deliberação e acompanhamento. O resultado será
levado à Retrospectiva da Sprint 4, prevista para 10/12. Não se antecipa a realização
da cerimônia nem se atribui decisão sem confirmação.

## Acompanhamento de 09/12/2026

Wagner confirmou que a Review e a Retrospectiva ocorreram em 09/12 às 7h
(Fortaleza), com a presença dos três integrantes. A equipe concordou com os
resultados e as ações da pauta. O planejamento continua com disponibilidade
flexível (R01), e os oito aceites de produto estão registrados no Jira (R05).

- **R08.** O CI e as verificações posteriores de interface no Edge cobriram a
  indisponibilidade local do Cypress. Wagner segue acompanhando o risco.
- **R10.** A integração de histórico e biblioteca entrou pelos PRs #87 e #82.
  A conciliação das migrações permitiu publicar a versão `222456d6`.
  [Homologação 48153550318](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48153550318)
- **I-S4-01.** Aberto desde 03/12. Em 09/12, o Drive voltou a recusar a escrita
  no Registro central com erro 403. Wagner mantém o encaminhamento ao
  proprietário para obter acesso e publicar o adendo. A referência de
  acompanhamento é a [GK-181](https://pedrolucas0721.atlassian.net/browse/GK-181).
- **GK-189.** A dificuldade no pagamento Android segue para acompanhamento no
  refinamento. [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189)

As três ações listadas no corte de 03/12 foram confirmadas e constam na
[Ata da Retrospectiva](https://docs.google.com/document/d/1Ta9MnN6QKAApfRMMHa7BCLmUwliqkNRF6SvET61Ja4E/edit).
