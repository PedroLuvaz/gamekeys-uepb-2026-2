# language: pt
@US-23
Funcionalidade: Histórico de pedidos do cliente
  Cenário: Cliente acompanha pedidos anteriores
    Dado que tenho pedidos na GK-23
    Quando abro meus pedidos na GK-23
    Então vejo os pedidos em ordem com data, status e total na GK-23

  Cenário: Cliente sem pedidos
    Dado que não tenho pedidos na GK-23
    Quando abro meus pedidos na GK-23
    Então vejo o histórico vazio e acesso ao catálogo na GK-23

  Cenário: Visitante deve entrar
    Dado que não tenho sessão na GK-23
    Quando abro meus pedidos na GK-23
    Então volto ao login com retorno aos pedidos na GK-23

  Cenário: Sessão expirada no servidor
    Dado que o histórico responde sessão expirada na GK-23
    Quando abro meus pedidos na GK-23
    Então volto ao login com retorno aos pedidos na GK-23

  Cenário: Falha temporária com recuperação
    Dado que o histórico está indisponível na GK-23
    Quando abro meus pedidos na GK-23
    Então vejo um erro recuperável de histórico na GK-23
    Quando tento carregar os pedidos novamente na GK-23
    Então vejo os pedidos em ordem com data, status e total na GK-23

  Cenário: Resposta incompleta não exibe dados incorretos
    Dado que o histórico retorna dados inválidos na GK-23
    Quando abro meus pedidos na GK-23
    Então vejo um erro recuperável de histórico na GK-23

  Cenário: Paginação mantém os limites e a URL
    Dado que tenho mais de uma página na GK-23
    Quando abro meus pedidos na GK-23
    E avanço para a próxima página na GK-23
    Então vejo somente a segunda página na GK-23

  Cenário: Página fora do total permite voltar
    Dado que acesso uma página além do total na GK-23
    Quando abro meus pedidos na GK-23
    Então posso voltar à primeira página na GK-23

  Cenário: Carregamento visível
    Dado que o histórico demora na GK-23
    Quando abro meus pedidos na GK-23
    Então vejo o carregamento dos pedidos na GK-23
    E vejo os pedidos em ordem com data, status e total na GK-23

  Cenário: Pedido alheio não revela dados na interface
    Dado que tento abrir pedido alheio na GK-23
    Quando abro o detalhe desse pedido na GK-23
    Então vejo pedido não encontrado sem chaves na GK-23

  Cenário: Histórico funciona no celular
    Dado que tenho pedidos na GK-23
    E uso uma tela pequena na GK-23
    Quando abro meus pedidos na GK-23
    Então vejo os pedidos sem rolagem horizontal na GK-23

  Cenário: Administrador não usa histórico de cliente
    Dado que sou administrador na GK-23
    Quando abro meus pedidos na GK-23
    Então vejo um erro recuperável de histórico na GK-23
