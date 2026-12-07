# GK-20 — busca e filtros no catálogo

Decisão de refinamento do PO Rodrigo nesta implementação (07/12/2026): o visitante pode combinar busca por título, gênero, plataforma, preço mínimo e preço máximo. Os dois limites são inclusivos. Limpar filtros volta ao catálogo completo. QA independente permanece com Pedro (GK-169).

## Contrato

`GET /jogos` conserva `itens`, `pagina`, `por_pagina`, `total` e `total_paginas`, inclusive quando não há resultados. Novos parâmetros opcionais:

| Parâmetro | Regra |
| --- | --- |
| `busca` | Até 150 caracteres; substring literal do título, sem diferenciar maiúsculas ou acentos. `%`, `_` e aspas são texto. |
| `genero` | Nome exato da categoria, sem diferenciar maiúsculas; até 60 caracteres. |
| `plataforma` | Valor exato, sem diferenciar maiúsculas; até 80 caracteres. |
| `preco_min`, `preco_max` | Valor decimal de 0 a 99999999.99, inclusivo; mínimo não pode superar máximo. |
| `pagina` | Página a partir de 1, como na GK-9. |

Parâmetros inválidos recebem HTTP 422. O total e o número de páginas são calculados **depois** dos filtros; a página é selecionada em ordem por `nome, id`. Página além da última mantém o total filtrado e devolve `itens: []`.

`GET /jogos/filtros` devolve `{ "generos": ["..."], "plataformas": ["..."] }`, com valores distintos dos jogos ativos. A interface usa essas opções em vez de uma lista fixa. Falha de banco recebe 503 com mensagem genérica em português em ambos os endpoints.

Não há nova tabela ou migração. A consulta usa parâmetros SQL e `position` para tratar os caracteres especiais como texto literal. A remoção de acentos cobre os caracteres usados em português no título; a busca em outros alfabetos não tem normalização transliterada.

## Cenários Gherkin e verificação

- **Dado** um título `Lâmina do Sertão`, **quando** buscar `LAMINA`, **então** o jogo aparece (QA-R3-025).
- **Dado** nenhum título correspondente, **quando** buscar, **então** a interface mostra “Nenhum jogo encontrado” (QA-R3-026).
- **Dado** gênero, plataforma e faixa selecionados, **quando** combiná-los com a busca, **então** apenas a interseção aparece e os limites entram no resultado (QA-R3-027).
- **Dado** `%`, `_` ou aspas, **quando** buscar, **então** são texto literal (QA-R3-028).
- **Dado** mais de 20 resultados filtrados, **quando** avançar a página, **então** o total e os filtros permanecem (QA-R3-029).

Testes automatizados de autoria do desenvolvimento não substituem execução e parecer independente de Pedro, CI, homologação, revisão de PR ou aceite formal da DoD.
