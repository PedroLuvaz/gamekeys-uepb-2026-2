# language: pt
@GK-199
Funcionalidade: Administração do catálogo de jogos

  Cenário: Administrador consulta jogos ativos e inativos em uma tela pequena
    Dado que acesso a gestão de jogos no celular
    Então vejo os jogos ativos e inativos
    E a tela da gestão cabe na largura do celular

  Cenário: Administrador cadastra e edita um jogo
    Dado que abro a gestão de jogos como administrador
    Quando cadastro um jogo com preço em reais
    Então vejo o novo jogo na lista com estoque inicial zero
    Quando edito o preço de um jogo que tem chaves
    Então vejo o preço atualizado e o estoque preservado

  Cenário: Administrador precisa confirmar a desativação
    Dado que abro a gestão de jogos como administrador
    Quando cancelo a desativação de um jogo
    Então o jogo permanece ativo
    Quando confirmo a desativação do jogo
    Então o jogo segue na gestão como inativo com as mesmas chaves

  Cenário: Slug duplicado pode ser corrigido no mesmo formulário
    Dado que abro a gestão de jogos como administrador
    E o servidor informa que o endereço do jogo já está em uso
    Quando cadastro um jogo com preço em reais
    Então vejo o erro em português e meus dados continuam no formulário

  Cenário: Sessão expirada durante uma edição retorna ao login
    Dado que abro a gestão de jogos como administrador
    E minha sessão expira ao salvar um jogo
    Quando edito o preço de um jogo que tem chaves
    Então volto ao login com retorno para a gestão de jogos

  Cenário: A permissão administrativa é revalidada ao carregar os jogos
    Dado que o servidor retira a permissão de listar jogos
    Quando abro a gestão de jogos da GK-199
    Então a gestão esconde os jogos e exibe a recusa de acesso
