# GK-75 — Protocolo e evidências de usabilidade

Modelo inicial da Release 3 / Sprint 4, preparado em 27/11/2026 pelo Wagner. Protocolo preenchido pelo QA em 03/12/2026. Responsável: Pedro (QA, GK-175). Consolidação e revisão: Rodrigo (PO, GK-176). Fonte: [GK-75](https://pedrolucas0721.atlassian.net/browse/GK-75), driver DA-USA-I1-03. Rastreia também a [GK-52](https://pedrolucas0721.atlassian.net/browse/GK-52), sem pontuação duplicada.

Situação em 08/12/2026: **protocolo pronto e homologação publicada; sessões a realizar.** A [planilha de registro das sessões](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) está no Drive e calcula o resultado sozinha. Nenhum resultado da R3 é declarado aqui. O resultado da R2 (5/5, média de 186,6 s, [registro de 24/11](../../../release-2/sprint-3/testes/REGISTRO-Q05-PRESENCIAL-2026-11-24.md)) é só linha de base e não substitui esta medição.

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
| Data e aplicador | A preencher no dia das sessões (aplicador: Pedro; consolidação: Rodrigo) |
| Commit, versão e ambiente | `ad76e77` (`/saude/versao` em 08/12), https://gamekeys-web.vercel.app. Conferir de novo no dia das sessões |
| Preparação dos dados de teste | Chaves fictícias `GK-DEMO-SEM-VALOR-...` da carga de demonstração; cada participante cria a própria conta |
| Passos para repetir | 1) Abrir a página inicial em janela anônima. 2) Ler a tarefa. 3) Iniciar o cronômetro. 4) Anotar as etapas e os travamentos. 5) Parar quando a chave aparecer na biblioteca ou aos 300 s |

## Resultado e evidências

A medir. Nenhuma sessão da R3 foi realizada até 08/12/2026. Registrar cada sessão na planilha do Drive e transcrever aqui no fechamento.

| Sessão | Participante (código) | Nunca usou o sistema? | Tempo (s) | Concluiu sem ajuda? | Onde travou | Ajuste aberto |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | P1 | — | — | — | — | — |
| S2 | P2 | — | — | — | — | — |
| S3 | P3 | — | — | — | — | — |
| S4 | P4 | — | — | — | — | — |
| S5 | P5 | — | — | — | — | — |
| **Resultado** | | | **média —** | **— / 5** | | |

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
- Aceite do PO: a registrar após as sessões.
- PR, execução do CI e evidências: a preencher.
