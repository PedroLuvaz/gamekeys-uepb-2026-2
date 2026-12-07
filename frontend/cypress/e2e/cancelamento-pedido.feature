# language: pt
@US-18
Funcionalidade: Cancelar pedido não pago

  Cenário: Cliente confirma e cancela o pedido pendente
    Dado que abri meu pedido pendente para cancelar
    Quando confirmo o cancelamento do pedido
    Então vejo o pedido cancelado e uma mensagem de sucesso

  Cenário: Cliente desiste na confirmação
    Dado que abri meu pedido pendente para cancelar
    Quando desisto da confirmação do cancelamento
    Então o pedido permanece pendente sem chamar a API de cancelamento

  Cenário: API recusa o cancelamento
    Dado que abri meu pedido pendente para cancelar
    E a API recusa o cancelamento
    Quando confirmo o cancelamento do pedido
    Então vejo a recusa sem mensagem de sucesso

  Cenário: Dois cliques não enviam duas requisições
    Dado que abri meu pedido pendente para cancelar
    E a API demora a cancelar
    Quando tento cancelar duas vezes
    Então a API recebe apenas um cancelamento

  Cenário: Pedido pago não oferece cancelamento
    Dado que abri meu pedido pago
    Então não vejo a opção de cancelar

  @mobile
  Cenário: Ação de cancelamento cabe no celular
    Dado que abri meu pedido pendente para cancelar em 320 pixels
    Então a opção de cancelar cabe na largura do celular
