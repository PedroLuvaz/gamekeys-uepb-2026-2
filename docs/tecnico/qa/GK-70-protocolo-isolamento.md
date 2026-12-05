# GK-70 / GK-162 — Protocolo de isolamento entre clientes

Responsável: Wagner Tiburcio da Silva Junior. Release 3 / Sprint 4.
Driver: DA-SEG-I2-01. Revisão e execução independente: Pedro (GK-163).
Aceite: Rodrigo (PO). A proteção pertence à GK-49; este protocolo mede seu efeito.

## Dados e segurança da execução

O executável `backend/qa/gk70_isolamento.py` aceita exclusivamente
`gamekeys_teste` em PostgreSQL local (loopback), antes de conectar. Não aplica
migrações, não recria schemas e não aceita Neon ou banco de produção. Migrações
devem estar aplicadas pelo responsável do ambiente local/CI.

Cria um jogo com duas chaves fictícias e duas contas de cliente, com um pedido
pago/entregue para cada um. Reservas e pagamentos percorrem a API e os serviços
reais; JWTs são válidos e a autenticação consulta o banco. O relatório registra
somente nomes dos casos, respostas HTTP e indicadores: não contém tokens,
credenciais, e-mails ou códigos de ativação. Os dados da rodada são removidos
em `finally`, inclusive pagamentos; não se apagam dados de outras rodadas.

## Matriz e indicador

Cada caso é executado nas duas direções (A → B e B → A).

| Caso | Esperado | Uso no indicador |
| --- | --- | --- |
| Consultar o próprio pedido entregue | 200, chave própria e nenhum código alheio | Controle positivo |
| Consultar pedido inexistente | 404, `Pedido não encontrado.` | Controle de resposta |
| Consultar pedido alheio pelo ID | Mesmo 404 e corpo do inexistente | 2 tentativas cruzadas |
| Pagar pedido alheio pelo ID | Mesmo 404 e corpo do inexistente | 2 tentativas cruzadas |
| Consultar histórico | Só o próprio pedido, sem códigos | Controle de titularidade |
| Acrescentar outro cliente na query do histórico | Identidade da sessão prevalece | Controle de adulteração |
| Consultar biblioteca | 200, somente a chave própria | Controle positivo de biblioteca |
| Acrescentar IDs alheios na query da biblioteca | Apenas chave própria | Controle de adulteração |
| Abrir caminho de chave por ID não oferecido pela API | 404 | Controle de rota ausente, fora do denominador |
| Consultar histórico/biblioteca sem sessão | 401 | Controle de autenticação |

Indicador = `recusas_404 / tentativas_cruzadas × 100`, meta **100%** nas quatro
operações por identificador que a API realmente oferece, com **zero vazamentos**
e todos os controles aprovados. Um 404 de rota inexistente não é contabilizado
como comprovação da titularidade. A biblioteca atual não oferece leitura de
chave por ID: a prova é sua consulta positiva autenticada e a tentativa de
substituir o dono pela query, não um endpoint inventado.

O escopo **pedidos** executa 13 controles e informa `atendeu_integral: false`
e `biblioteca_verificada: false`, mesmo se todos passarem. O escopo **completo**
exige `/biblioteca` integrada e executa 20 controles; recusa prosseguir antes de
criar dados se a rota não existir. Falhas HTTP, de conteúdo ou vazamentos fazem
o processo terminar com erro. Não há teste de biblioteca silenciosamente pulado.

## Reprodução

No ambiente local de testes, a partir de `backend/`, definir `TEST_DATABASE_URL`
para o banco local isolado e executar as migrações nesse mesmo banco.

```bash
# Antes da integração da biblioteca: relatório parcial explícito.
python -m qa.gk70_isolamento --escopo pedidos --commit <SHA-completo>

# Com GK-17/GK-23/GK-49 integradas: protocolo completo.
python -m qa.gk70_isolamento --commit <SHA-completo>
```

Não executar simultaneamente com pytest nesse banco: a fixture do pytest recria
os schemas. Os testes de regressão do protocolo estão em
`backend/tests/test_isolamento_gk70_banco.py`; verificam o acesso cruzado real e
impedem que biblioteca ausente seja tratada como prova válida.

## Evidências, integração e fechamento

Desde 05/12/2026, com a biblioteca integrada à `main` pelo PR #82, o CI executa o
escopo completo depois da regressão e guarda `backend/relatorios/isolamento-gk70.json`
no artefato `relatorios-de-teste`. Antes disso, rodava só o escopo de pedidos. O relatório é associado ao SHA de cada execução. A descrição
do PR vincula os runs e artefatos conferidos desse commit, como exige o projeto.

A execução independente do driver na versão integrada (GK-163) foi feita pelo QA em
05/12 na `main` `225d61d`: 20 controles, 4/4 recusas 404, zero vazamentos
([registro](../../release-3/sprint-4/testes/REGISTRO-QA-2026-12-05.md)). Isso não
afirma homologação nem aceite do PO.

Para fechar o driver: Pedro confere a execução integrada e explora a interface
(GK-163); Wagner realiza a validação independente da entrega GK-49 (GK-174),
sem revisar a própria implementação; Rodrigo registra o aceite. O protocolo e
seu relatório não substituem essas etapas.

## Verificação local da combinação — 02/12/2026

Execução de Wagner às 21h14 (Fortaleza), combinando localmente a entrega do
protocolo `ca79969` com a biblioteca de Pedro `596124f`. Snapshot local completo:
`187f291d1bff332947286998004a274cd0d86119`. A resolução de conflitos apenas
preservou os imports/registro das duas rotas e as duas seções do README.
Essa combinação não foi enviada à `main` ou incorporada aos PRs de implementação.

Resultado: **20 controles aprovados, 4/4 tentativas cruzadas recusadas com 404
(100%), zero vazamentos e dados fictícios removidos**. Os controles positivos de
pedido e biblioteca foram aprovados para os dois clientes, assim como as
tentativas de substituir identidade pela query. O JSON não contém credenciais,
tokens ou códigos: [relatório publicável](evidencias/GK-70-combinacao-local-2026-12-02.json).

O resultado comprova a execução técnica dessa combinação. GK-163, integração
definitiva, validação independente e aceite do PO seguem o fluxo dos cards.
