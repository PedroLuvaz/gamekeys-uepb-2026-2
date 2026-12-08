# GK-75 — Protocolo e evidências de usabilidade

Modelo inicial da Release 3 / Sprint 4, preparado em 27/11/2026 pelo Wagner. Protocolo preenchido pelo QA em 03/12/2026. Responsável: Pedro (QA, GK-175). Consolidação e revisão: Rodrigo (PO, GK-176). Fonte: [GK-75](https://pedrolucas0721.atlassian.net/browse/GK-75), driver DA-USA-I1-03. Rastreia também a [GK-52](https://pedrolucas0721.atlassian.net/browse/GK-52), sem pontuação duplicada.

Situação em 08/12/2026: **cinco sessões realizadas na homologação; meta atingida com 4 de 5, conforme os registros do aplicador.** Os dados vêm da [planilha de registro das sessões](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) e foram transcritos na seção "Resultado e evidências". Rodrigo consolidou o resultado na [GK-176](https://pedrolucas0721.atlassian.net/browse/GK-176) e registrou o aceite do PO em 08/12 ([comentário do PO na GK-75](https://pedrolucas0721.atlassian.net/browse/GK-75)). QA-R3-030 executado e aprovado. O resultado da R2 (5/5, média de 186,6 s, [registro de 24/11](../../../release-2/sprint-3/testes/REGISTRO-Q05-PRESENCIAL-2026-11-24.md)) é só linha de base e não substitui esta medição.

## Objetivo e escopo

Medir o fluxo de cadastro, compra e localização da chave na versão integrada da Release 3. Em relação à R2, a diferença é a última etapa: a pessoa precisa **encontrar a chave na biblioteca** (GK-17), não só ver o código na tela do pedido.

Pré-condições para começar as sessões:

- GK-17 (biblioteca: API e tela) integrada e publicada em homologação. **Cumprida na noite de 07/12 (22h56, Fortaleza):** o `ad76e77` foi publicado depois de o DevOps aplicar as migrações. O smoke QA-R3-033 foi aprovado com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)). O prazo original era 07/12.
- Catálogo com chaves fictícias disponíveis para pelo menos 5 compras no ambiente das sessões.
- Mesmo commit e mesmo ambiente nas cinco sessões.

Se a biblioteca não estiver em homologação até 07/12, as sessões passam para 09/12 ou para a Sprint 5, com registro explícito no pré-relatório e no card.

## Cenários e medida

**Meta do driver:** pelo menos 4 de 5 participantes concluem a tarefa em até 300 segundos, sem ajuda.

**Tarefa lida ao participante, sempre com as mesmas palavras:**

> "Crie uma conta, compre um jogo de sua escolha e mostre onde está a chave que você comprou."

**Regras:**

1. Participantes que nunca usaram o GameKeys e que não participaram das sessões da R2.
2. O cronômetro começa quando a página inicial abre e para quando a chave aparece na biblioteca.
3. Qualquer pergunta respondida pelo aplicador conta como ajuda. Repetir a tarefa com as mesmas palavras não conta.
4. Limite de 300 s. Ao atingir o limite, a sessão termina como "não concluída".
5. O aplicador só observa e anota onde a pessoa hesitou ou travou.
6. Cada travamento vira um bug ou uma história de ajuste no Jira (cenário 2 da GK-52).

**Etapas observadas em cada sessão:** cadastro, login, escolha do jogo, carrinho, finalização, pagamento simulado e chave encontrada na biblioteca.

## Ambiente e reprodução

| Campo | Registro |
| --- | --- |
| Data e aplicador | 08/12/2026, das 9h15 às 11h18. Aplicador: Pedro. Consolidação: Rodrigo (GK-176) |
| Commit, versão e ambiente | Homologação https://gamekeys-web.vercel.app no `ad76e77`, o mesmo do smoke QA-R3-033 aprovado em 08/12. O mesmo ambiente nas cinco sessões |
| Equipamentos | S1 desktop (Windows, Chrome); S2 notebook (macOS, Safari); S3 celular (Android, Chrome); S4 desktop (Windows, Edge); S5 celular (iOS, Safari) |
| Preparação dos dados de teste | Chaves fictícias `GK-DEMO-SEM-VALOR-...` da carga de demonstração; cada participante cria a própria conta |
| Passos para repetir | 1) Abrir a página inicial em janela anônima. 2) Ler a tarefa. 3) Iniciar o cronômetro. 4) Anotar as etapas e os travamentos. 5) Parar quando a chave aparecer na biblioteca ou aos 300 s |

## Resultado e evidências

Fonte: [planilha de registro das sessões](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit), preenchida pelo aplicador em 08/12/2026.

| Sessão | Participante (código) | Nunca usou o sistema? | Tempo (s) | Concluiu sem ajuda? | Onde travou | Ajuste aberto |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | P1 | Sim | 184 | Sim | Nenhum | Não |
| S2 | P2 | Sim | 142 | Sim | Nenhum | Não |
| S3 | P3 | Sim | 348 | Não: pediu orientação e passou de 300 s | Finalização e pagamento (botão "Confirmar pagamento" no celular) | [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189), aberta para investigação |
| S4 | P4 | Sim | 236 | Sim | Nenhum | Não |
| S5 | P5 | Sim | 211 | Sim | Nenhum | Não |
| **Resultado** | | | **média 224,2** | **4 / 5** | | |

**Meta do driver atingida: 4 de 5 sessões concluídas sem ajuda em até 300 s (80%), conforme os registros do aplicador na planilha.** A média de 224,2 s soma as cinco sessões (1.121 s ÷ 5). Sem a S3, a média das quatro sessões na meta é 193,3 s.

Etapas observadas: S1, S2, S4 e S5 passaram por todas as etapas sem dificuldade. Na S3, cadastro, login, escolha do jogo e carrinho foram feitos sem dificuldade, e a finalização e o pagamento, com dificuldade. A pessoa demorou a achar o botão de confirmar o pagamento no celular e pediu orientação. Depois achou a chave na biblioteca.

Observações do aplicador, resumidas: S2 achou a chave na biblioteca de imediato; S4 leu os detalhes da chave antes de finalizar; S5 não teve dificuldade no iOS.

**Ajustes e pontos de atenção na planilha:**

- **S3 e regra 4.** A planilha marca a S3 como concluída em 348 s. Pela regra 4, a sessão termina aos 300 s como "não concluída". Para a meta não muda nada, porque a S3 já estava fora pelo pedido de ajuda.
- **Ajuste da S3.** A planilha citava a GK-182, que no Jira é outra subtarefa ("Validar e acompanhar as ações da Retrospectiva anterior"). Na conferência inicial, a referência foi trocada por "Bug a abrir". Em 08/12, abriu-se a [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) para investigar o botão de pagamento no celular (regra 6 e cenário 2 da GK-52).
- **Colunas de elegibilidade de P2 e P5.** Em 08/12 a planilha marcava P2 como "já usou o GameKeys" e "participou da R2", e P5 como "já usou o GameKeys". O aplicador informou que foi erro de digitação, e a planilha foi corrigida: as cinco pessoas nunca usaram o sistema e nenhuma participou da R2.
- **Cálculo.** As colunas "Dentro da meta" e o resumo "4 de 5" estão digitados, não calculados por fórmula. O total foi conferido à mão a partir das colunas de tempo e ajuda.
- **S5.** A observação diz que a pessoa "exibiu o código da chave logo após a compra". A planilha marca a etapa "Chave na biblioteca" como OK, e o tempo parou nela, como pede a regra 2.

Comparação com a R2 (só referência): 5/5 e média de 186,6 s, numa tarefa que terminava na tela do pedido. Na R3 a tarefa vai até a biblioteca e inclui duas sessões em celular.

Cálculo do indicador: número de sessões concluídas sem ajuda em até 300 s, dividido por 5. A meta é atingida com 4/5 ou mais.

## Ensaio automatizado A01–A05 (08/12/2026) — não conta para a meta

Antes das sessões, o QA rodou um robô na homologação publicada (`ad76e77`). O robô fez cinco vezes a tarefa completa pela interface: abrir a página inicial, criar conta, entrar, escolher o jogo, carrinho, finalização, pagamento simulado e chave na biblioteca. O cronômetro seguiu a mesma regra das sessões.

| Rodada | Concluiu | Tempo (s) |
|---|---|---|
| A01 | Sim | 7,0 |
| A02 | Sim | 4,6 |
| A03 | Sim | 4,0 |
| A04 | Sim | 3,8 |
| A05 | Sim | 4,1 |

**Resultado: 5 de 5 rodadas concluíram o fluxo, com média de 4,7 s.**
- Evidência: [JSON](GK-75-ensaio-automatizado-2026-12-08.json).
- Roteiro: [qa/qa_gk75_ensaio.cjs](qa/qa_gk75_ensaio.cjs).

O ensaio só prova que a tarefa publicada funciona de ponta a ponta e que nenhuma etapa bloqueia o fluxo. **Ele não mede usabilidade e não entra na meta do driver**, que exige pessoas reais que nunca usaram o sistema, como na R2 (ensaio A01–A05 separado das sessões P01–P05). A meta continua dependendo das cinco sessões acima.

## Privacidade

Os nomes reais ficam fora do repositório e do Drive público; usar só os códigos P1 a P5. Não registrar e-mails, senhas, tokens nem códigos completos de chave.

## Parecer e revisão

- Executor: Pedro (QA), GK-175.
- Revisão independente das evidências e consolidação: Rodrigo (PO), GK-176.
- Aceite do PO: registrado pelo Rodrigo em 08/12/2026 ([comentário do PO na GK-75](https://pedrolucas0721.atlassian.net/browse/GK-75)), com a ressalva da S3 (pagamento no celular), que precisa de triagem.
- Evidências: [planilha de registro das sessões](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) (08/12/2026) e o ensaio automatizado A01–A05.
