<!-- Cópia legível da versão nativa do Drive, 21/12/2026. -->

[Documento no Drive](https://docs.google.com/document/d/1qMvA38xHSiahqObI-RYLcQQfwSrGV8lCzy3j8x5D6Xo/edit)

# **Ata da Retrospectiva — Sprint 5**

## *GameKeys · UEPB · Release 3*

Retrospectiva realizada em 21/12/2026, conforme confirmação do Scrum Master. A ata reúne fatos observados, avaliações dos integrantes e encaminhamentos para a Release 4\.

## **Fatos do período**

• Sprint 5: 14 cards e 33 pontos concluídos; QA registrou matriz 20/20, smoke 24/24, regressão 437/437 e 13/13 PRs revisados.

• A Release 3 v0.3.0 foi publicada; homologação run \#48 e CI da main 12/12 passaram.

• A correção mobile GK-189 exigiu novo ciclo de ajuste e reteste QA-R3-051; o reteste passou nos três aparelhos.

• A publicação pelo Vercel ficou concentrada no titular Pedro por limitação do plano. Os PRs \#114/\#118 foram substituídos/encerrados após Pedro publicar as versões autorizadas.

• A integração Jira–GitHub teve atraso de atualização do painel; PR \#112 foi detectado automaticamente, e a conferência visual do painel segue como ressalva.

• A conta administrativa temporária e os dados de teste foram desativados/limpos após o QA.

## **Propostas do PO para a próxima release**

1\. Confirmar dono e caminho de publicação no Vercel no início da release. Responsável proposto: Pedro (PO/DevOps). Prazo: antes do primeiro deploy da Sprint 6\.

2\. Fazer uma checagem de Jira–GitHub com um card de teste assim que as branches/PRs da Sprint 6 começarem. Responsáveis propostos: Rodrigo (SM) e Pedro. Prazo: início da Sprint 6\.

3\. Reservar um dispositivo iPhone e aparelhos Android para o reteste mobile antes de aprovar a história. Responsáveis propostos: Wagner (QA) e Rodrigo. Prazo: planejamento da Sprint 6\.

4\. Confirmar estimativas e critérios de aceite dos itens da Sprint 6 na Planning Poker, antes de iniciar o trabalho. Responsáveis propostos: equipe, facilitação de Rodrigo (SM). Prazo: Sprint Planning.

## **Passagem de papéis planejada para a Release 4**

Rodrigo: Scrum Master. Pedro: PO/DevOps. Wagner: QA. A configuração planejada foi registrada no README pelo [PR \#121](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/121).

## **Avaliações entre pares — pareceres do PO (21/12)**

Rodrigo (PO/DevOps): concluiu a publicação das Release Notes, aceitou as histórias e atualizou os registros de DoD e métricas. Ponto de melhoria: antecipar a revisão de DoR e a atualização das evidências para evitar cortes desatualizados.

Pedro (QA): fechou matriz 20/20, smoke 24/24, regressão 437/437, revisou 13/13 PRs e aprovou QA-R3-051. Ponto de melhoria: iniciar a conferência Jira–GitHub no começo da release.

Wagner (Scrum Master): coordenou a Sprint 5 e manteve o acompanhamento da equipe até a preparação da Review. Ponto de melhoria: atualizar registros de planejamento e métricas em cada corte.

Os pareceres acima pertencem ao PO. A avaliação do Scrum Master está registrada ao final do documento, com base nas contribuições verificadas na Sprint 5\.

## **Registro de realização e encaminhamentos**

O Scrum Master confirmou a realização da Retrospectiva em 21/12. Os quatro encaminhamentos de processo mantêm os responsáveis e marcos propostos para a Sprint 6\. A gestão acompanha os riscos residuais do Vercel e da integração Jira–GitHub, com continuidade no início da nova release.



## **Retrospectiva da Release 3 — síntese**

O ciclo concluiu 65/65 SP: Sprint 4 com 32/32 e Sprint 5 com 33/33. QA da R3: matriz 20/20, smoke 24/24, regressão 437/437 e reteste mobile aprovado. Release v0.3.0 publicada. A avaliação de processo prioriza a padronização do fluxo Vercel, a conferência antecipada de Jira–GitHub, dispositivos para reteste e DoR na próxima Planning.

As avaliações individuais a seguir são de autoria do Scrum Master; os pareceres anteriores do PO foram preservados. Pedro responde pela avaliação em seu próprio nome.

## **Avaliação entre pares — Wagner (Scrum Master), 21/12/2026**

Pedro (QA e desenvolvimento). Contribuiu com a implementação do cadastro de chaves em lote e a validação criteriosa da Release 3\. Manteve evidências registradas, colaborou nos retestes e na revisão dos PRs. Seu cuidado com a qualidade ajudou a equipe a concluir a matriz de testes e entregar uma versão confiável.

Rodrigo (PO e DevOps). Conduziu a priorização, homologação e os aceites, ajudou a resolver o problema do pagamento no celular e organizou a publicação da Release 3\. A comunicação e o acompanhamento das entregas contribuíram para o fechamento de todos os pontos e para o alinhamento da equipe.

Autoavaliação de Wagner (Scrum Master e desenvolvimento). Trabalhei na administração de jogos e segurança das rotas, validei independentemente o comportamento do lote e acompanhei os impedimentos, os PRs e os resultados da sprint. Mantive a organização do projeto e a comunicação com os colegas. Para a próxima release, pretendo continuar a registrar os resultados de forma progressiva e apoiar a antecipação dos testes e evidências.

Síntese. A participação e a colaboração dos três integrantes contribuíram para o cumprimento do objetivo da Sprint 5\. Como oportunidade de evolução do trabalho coletivo, manter os responsáveis e prazos das ações de melhoria propostos para a Sprint 6\.
