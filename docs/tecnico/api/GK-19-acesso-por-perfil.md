# GK-19 — Controle de acesso por perfil

A entrada da área administrativa está em `/administracao` no front-end e em
`GET /administracao` na API. A rota usa JWT e consulta o usuário ativo no banco em
cada requisição; somente o perfil vigente `administrador` recebe acesso.

| Situação | Resposta da API |
| --- | --- |
| Administrador ativo | 200, dados públicos da própria conta |
| Cliente autenticado | 403, área exclusiva de administradores |
| Visitante, token inválido/expirado ou conta inativa | 401 |
| Falha na autenticação por indisponibilidade do banco | 503, mensagem sem detalhes da conexão |

O menu é exibido para a sessão administrativa, mas a autorização é feita no
servidor mesmo quando o usuário acessa a URL diretamente ou altera a sessão local.
Um token emitido antes da remoção do perfil administrativo perde esse acesso na
próxima requisição. A dependência `administrador_atual` pode ser reutilizada nas
rotas administrativas das próximas entregas.

Esta US habilita o acesso à área. O CRUD de jogos e o cadastro de chaves em lote
continuam no escopo de suas próprias histórias. Não há migração: o perfil já existe
em `core.usuarios`.

## Verificação

- `backend/tests/test_administracao.py`: JWT, ausência/expiração de token, mudança
  de perfil vigente, inativação e falha do banco.
- `backend/tests/test_administracao_banco.py`: autorização com JWT e PostgreSQL real
  no banco local isolado `gamekeys_teste`.
- `frontend/cypress/e2e/administracao.feature`: administrador, cliente, visitante,
  expiração, recuperação, resposta inválida, sessão local adulterada e carregamento.

A revisão é de outro integrante, o QA é de Pedro e o aceite da US cabe ao PO Rodrigo.
