# GK-21 e GK-50 — API de administração de jogos

As rotas exigem JWT de um usuário ativo com perfil de administrador no banco.
Sem token válido, a API responde 401. Uma sessão válida de cliente recebe 403.

| Método | Caminho | Sucesso |
| --- | --- | --- |
| GET | `/administracao/jogos?pagina=1` | 200. Jogos ativos e inativos, ordenados por nome e ID, em páginas de 20 itens |
| GET | `/administracao/categorias` | 200. Categorias cadastradas com `id` e `nome` |
| POST | `/administracao/jogos` | 201. Jogo ativo, disponível no catálogo público e inicialmente sem chaves |
| PUT | `/administracao/jogos/{jogo_id}` | 200. Atualiza os dados de catálogo e preserva a situação e o estoque |
| DELETE | `/administracao/jogos/{jogo_id}` | 204. Desativa o jogo e preserva os pedidos, os preços gravados e as chaves |

## Corpo de cadastro e edição

```json
{
  "categoria_id": 1,
  "slug": "jogo-de-exemplo",
  "nome": "Jogo de exemplo",
  "descricao": "Descrição para a página do jogo.",
  "preco": "59.90",
  "plataforma": "PC",
  "classificacao": "L",
  "capa_url": null
}
```

Use um `categoria_id` retornado pela rota de categorias. O slug permite letras
minúsculas sem acento, algarismos e hífens entre palavras. O preço aceita até
duas casas decimais. A classificação aceita `L`, `10`, `12`, `14`, `16` ou `18`.
A capa aceita uma URL HTTP(S) ou `null`.

A listagem retorna `itens`, `pagina`, `por_pagina`, `total` e `total_paginas`.
Cada jogo inclui os campos de cadastro e `id`, `ativo` e `chaves_disponiveis`.
Uma edição substitui os dados de catálogo. Use `capa_url: null` para remover a capa.

Dados inválidos ou uma categoria inexistente retornam 422. Um slug repetido
retorna 409. Editar ou desativar um jogo inexistente retorna 404. Desativar
novamente um jogo existente retorna 204. A indisponibilidade do banco retorna 503.
