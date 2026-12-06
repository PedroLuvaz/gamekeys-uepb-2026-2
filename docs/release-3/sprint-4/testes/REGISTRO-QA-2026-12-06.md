# Registro de QA — 06/12/2026

## GameKeys \| Release 3 \| Sprint 4 \| QA: Pedro Lucas Vaz de Andrade \| Card GK-155 (GK-188) \| Caso QA-R3-034 (Q-06)

O teste confere as mensagens das telas novas da Sprint 4 na versão integrada. Cada mensagem precisa estar em português, dizer qual é o problema e o que o cliente pode fazer. Isso foi testado também com a API fora do ar.

## Ambiente

| Campo | Registro |
|---|---|
| Data | 06/12/2026 |
| Executor | Pedro (QA) |
| Versão | Código da `main` em [`04870dc`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/04870dcfd10b140fb5ea5e0f52bfa05a705e9f3c). Desde então, os commits só mudaram documentos e o CI |
| Banco | PostgreSQL 16 local, `gamekeys_teste`, com as migrações da `main` |
| Front e API | Vite em 127.0.0.1:5173, com o proxy `/api` para a FastAPI em 127.0.0.1:8000 |
| API fora do ar | O roteiro para o processo da API no meio da execução. O proxy passa a responder 502, como acontece quando o servidor cai |

## Resultado

| Tela | Situação provocada | Mensagem exibida | Status |
|---|---|---|---|
| Biblioteca, histórico e administração | Visitante sem sessão | Vai para o login: "Entre com sua conta para acessar sua área protegida." (3 de 3 rotas) | APROVADO |
| Biblioteca | Cliente sem compras | "Sua biblioteca ainda está vazia. As chaves dos jogos que você comprar aparecem aqui depois do pagamento. Que tal escolher o primeiro?" e o link "Explorar catálogo" para `/` | APROVADO |
| Histórico | Cliente sem pedidos | "Sua primeira aventura começa aqui. Você ainda não fez pedidos. Explore o catálogo e encontre seu próximo jogo." | APROVADO |
| Administração | Cliente sem perfil de administrador | "Acesso restrito. Esta área é exclusiva de administradores." e o botão "Voltar à minha conta" | APROVADO |
| Pedido | Id inexistente ou de outro cliente | "Pedido não encontrado. Confira o número do pedido ou volte ao catálogo." | APROVADO |
| Biblioteca | API fora do ar | "Não foi possível carregar sua biblioteca" e o botão "Tentar novamente" | APROVADO |
| Histórico | API fora do ar | "Não foi possível carregar seus pedidos" e o botão "Tentar novamente" | APROVADO |
| Administração | API fora do ar | "Não foi possível verificar seu acesso" e o botão "Tentar novamente" | APROVADO |

Total: **10 de 10 verificações aprovadas** nas telas que já existem. Nenhum texto técnico ou em inglês apareceu: o roteiro procurou por "failed", "fetch", "error", "undefined", "null", "bad gateway", "internal server", códigos de status e termos parecidos.

**Situação do caso:** o caso segue **em aberto**, com execução parcial. As telas de cancelamento recusado (GK-18) e de busca sem resultado (GK-20) ainda não existem. Elas entram no mesmo roteiro quando os PRs chegarem. Por isso o QA-R3-034 não entra como executado na Q-08.

**Observação de usabilidade (baixa, não é defeito):** com a API fora do ar, o título e o texto repetem a mesma frase, e a tela não diz a causa provável. Sugestão para a Sprint 5: um texto como "O servidor não respondeu. Verifique sua conexão e tente novamente."

Roteiro: [qa/qa_r3_034_mensagens.cjs](qa/qa_r3_034_mensagens.cjs). As capturas de tela ficam com o QA e não vão para o repositório.

## Como repetir

1. Suba a API da `main` com `DATABASE_URL` apontando para o `gamekeys_teste` local. Suba o front com `pnpm dev --host 127.0.0.1 --port 5173`.
2. Rode `node qa/qa_r3_034_mensagens.cjs <pasta>`. Use `PARAR_API` para dizer como parar a API, por exemplo `PARAR_API="kill <pid>"`. O padrão é um `pkill` do processo do uvicorn.
