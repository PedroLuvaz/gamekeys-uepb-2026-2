# language: pt
@GK-20 @R3
Funcionalidade: Buscar e filtrar o catálogo
  O visitante combina busca, gênero, plataforma e preço sem perder a paginação.

  Cenário: Buscar sem diferenciar maiúsculas ou acentos e limpar filtros
    Dado que a API oferece jogos para a busca da GK-20
    Quando busco LAMINA no catálogo
    Então vejo Lâmina do Sertão e posso limpar a busca

  Cenário: Combinar filtros e manter a seleção ao paginar
    Dado que a API oferece jogos para a busca da GK-20
    Quando combino gênero, plataforma e preço
    Então a página seguinte mantém os filtros

  Cenário: Informar ausência de resultados
    Dado que a API oferece jogos para a busca da GK-20
    Quando busco um título inexistente
    Então vejo a mensagem de nenhum jogo encontrado
