# language: pt
@US-22
Funcionalidade: Cadastro de chaves em lote pela administração
  Regra do PO (13/12/2026): chave repetida no lote ou já cadastrada recusa o lote inteiro.

  Cenário: Lote válido aumenta o estoque
    Dado que sou administrador na tela de lote da GK-22
    Quando escolho o jogo "Lâmina do Sertão" na GK-22
    E colo 3 chaves novas na GK-22
    Então vejo "3 chaves no lote" na GK-22
    Quando envio o lote na GK-22
    Então vejo o lote cadastrado com 3 chaves e estoque 13 na GK-22
    E o campo de chaves fica vazio na GK-22

  Cenário: Chave repetida recusa o lote inteiro e aponta a linha
    Dado que sou administrador na tela de lote da GK-22
    E o servidor recusa o lote por chave repetida na linha 2 na GK-22
    Quando escolho o jogo "Lâmina do Sertão" na GK-22
    E colo 3 chaves novas na GK-22
    E envio o lote na GK-22
    Então vejo a recusa apontando a linha 2 na GK-22
    E as chaves continuam no campo para correção na GK-22

  Cenário: Envio sem jogo ou sem chaves não chama o servidor
    Dado que sou administrador na tela de lote da GK-22
    Quando envio o lote na GK-22
    Então vejo a mensagem "Escolha o jogo que vai receber as chaves." na GK-22
    Quando escolho o jogo "Lâmina do Sertão" na GK-22
    E envio o lote na GK-22
    Então vejo a mensagem "Cole ao menos uma chave, uma por linha." na GK-22
    E nenhum lote foi enviado na GK-22

  Cenário: Sessão expirada no envio volta ao login
    Dado que sou administrador na tela de lote da GK-22
    E o servidor responde sessão expirada ao lote na GK-22
    Quando escolho o jogo "Lâmina do Sertão" na GK-22
    E colo 3 chaves novas na GK-22
    E envio o lote na GK-22
    Então volto ao login com retorno à administração na GK-22

  Cenário: Falha do servidor informa que nada foi gravado
    Dado que sou administrador na tela de lote da GK-22
    E o servidor do lote está indisponível na GK-22
    Quando escolho o jogo "Lâmina do Sertão" na GK-22
    E colo 3 chaves novas na GK-22
    E envio o lote na GK-22
    Então vejo a mensagem "Nenhuma chave foi gravada." na GK-22
