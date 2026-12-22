<!-- Cópia legível da versão nativa do Drive, 21/12/2026. -->

[Documento no Drive](https://docs.google.com/document/d/1vGaL2AQ2UguggF1OSKoXnQM4KwtfYEF-Fn9gjK8CLFM/edit)

# Roteiro da Review \- Sprint 5

## *Projeto GameKeys , Gerência de Projeto , UEPB , 2026.2*

Equipe na Release 3: Wagner Tiburcio da Silva Junior (Scrum Master), Rodrigo Almeida Gomes (PO e DevOps) e Pedro Lucas Vaz de Andrade (QA)

Roteiro preparado em 16/12 e consolidado em 21/12, data da Review confirmada pelo Scrum Master. A apresentação tem como referência a Release 3 v0.3.0 e as evidências oficiais de QA e homologação.

# **Dados da apresentação**

| Campo | Valor |
| :---- | :---- |
| Data | 21/12/2026 — realizada |
| Quem apresenta | Wagner (facilitação); Rodrigo (PO); Pedro (QA). |
| Site | Homologação v0.3.0 — https\://gamekeys-web.vercel.app; evidências de administração, pois a conta temporária foi desativada. |
| Meta da sprint | Permitir que administradores mantenham jogos e reponham chaves com acesso restrito e gravação integral do lote. |
| Objetivo da Release 3 | Demonstrar o incremento e apresentar evidências de validação, homologação e rastreabilidade da Release 3\. |

# **1\. Checklist da véspera**

| Item | Responsável | Registro da preparação |
| :---- | :---- | :---- |
| Conferir ambiente e SHA | DevOps | Homologação run \#48 e CI da main aprovados. |
| Ensaiar administração de jogos | WAGNER TIBURCIO DA SILVA JUNIOR (SM) e QA | Administração publicada; QA de jogos e autorização concluído. |
| Confirmar versão do cadastro em lote | Autor do PR e QA independente | PR \#104 integrado; GK-204/GK-206 concluídas; 6/6 casos aprovados. |
| Conferir QA, homologação e cortes | QA, PO e DevOps | QA final 20/20, smoke 24/24, regressão 437/437; aceites registrados no Jira. |
| Conferir telas e links para a Review | WAGNER TIBURCIO DA SILVA JUNIOR (SM) | Roteiro, ata, Release Notes e evidências prontas para a Review. |

# **2\. Ordem da demonstração**

1\. Apresentar a meta e o resultado da Sprint 5 no Jira: 14/14 cards e 33/33 pontos concluídos; saldo real zero.

2\. Apresentar a administração de jogos e a desativação lógica pelas evidências aprovadas. A conta administrativa temporária foi desativada após o QA.

3\. Mostrar os resultados da matriz de autorização e o parecer do lote: gravação válida, recusa por duplicidade com a linha indicada e estoque preservado.

4\. Apresentar GK-74 (500 chaves, recusa em 0,183 s), reteste mobile em três aparelhos, QA independente e Release Notes v0.3.0. Os aceites do PO constam no Jira.

# **3\. Perguntas prováveis e respostas**

| Pergunta | Resposta curta | Onde mostrar |
| :---- | :---- | :---- |
| Como a desativação afeta pedidos antigos? | O jogo sai da vitrine. Pedidos, chaves e preços gravados permanecem no histórico. | [GK-198](https://pedrolucas0721.atlassian.net/browse/GK-198) |
| O que acontece se o lote tiver uma chave duplicada? | O lote inteiro é recusado. O estoque atual é preservado e a linha é indicada. | [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51) e [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) |
| Como comprovar o que foi homologado? | Apresentar o SHA implantado, o resultado do pipeline e os testes ou aceites correspondentes. | [GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194) e [relatório do pipeline](https://docs.google.com/document/d/13KxG-uAs2i4-YQUP_LTSt563xYzDFdg1sOwfpxu6Uro/edit) |

# **4\. Plano B**

Se a versão da Sprint 5 não estiver disponível em homologação, demonstrar localmente com o SHA identificado ou mostrar as evidências do CI. Apresentar esse trecho como prévia, com o bloqueio registrado na ata.

# **5\. Encaminhamentos**

| Encaminhamento | Responsável | Registro |
| :---- | :---- | :---- |
| Registrar feedback, aceites e pendências. | PO e SM | Aceites registrados no Jira e na Ata da Review de 21/12. |
| Revisar as melhorias da Sprint 4 e acordar ações da próxima etapa. | Equipe | Ações e avaliações registradas na Ata da Retrospectiva de 21/12. |
| Conferir a entrega final da Release 3\. | DevOps e PO | Release v0.3.0 publicada; Sprint ativa até 22/12. |
