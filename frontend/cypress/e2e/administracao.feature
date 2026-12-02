# language: pt
@US-19
Funcionalidade: Acesso à área administrativa por perfil
  Cenário: Administrador acessa pelo menu
    Dado que tenho uma sessão de administrador na GK-19
    Quando abro a administração na GK-19
    Então vejo a administração autorizada na GK-19

  Cenário: Cliente tenta abrir a área diretamente
    Dado que tenho uma sessão de cliente na GK-19
    Quando abro a administração na GK-19
    Então vejo a recusa de acesso na GK-19
    E não vejo o menu administrativo na GK-19

  Cenário: Visitante precisa autenticar
    Dado que não tenho sessão na GK-19
    Quando abro a administração na GK-19
    Então volto ao login com retorno à administração na GK-19

  Cenário: Servidor informa sessão expirada
    Dado que tenho uma sessão de administrador na GK-19
    E a verificação administrativa responde sessão expirada na GK-19
    Quando abro a administração na GK-19
    Então volto ao login com retorno à administração na GK-19

  Cenário: Falha temporária permite nova tentativa
    Dado que tenho uma sessão de administrador na GK-19
    E a verificação administrativa está indisponível na GK-19
    Quando abro a administração na GK-19
    Então vejo um erro recuperável na GK-19
    Quando tento verificar o acesso novamente na GK-19
    Então vejo a administração autorizada na GK-19

  Cenário: Resposta inválida não libera a administração
    Dado que tenho uma sessão de administrador na GK-19
    E a verificação administrativa retorna dados inválidos na GK-19
    Quando abro a administração na GK-19
    Então vejo um erro recuperável na GK-19

  Cenário: Sessão local adulterada não substitui a autorização do servidor
    Dado que tenho uma sessão de administrador na GK-19
    E o servidor recusa meu perfil na GK-19
    Quando abro a administração na GK-19
    Então vejo a recusa de acesso na GK-19

  Cenário: Verificação em curso mostra carregamento
    Dado que tenho uma sessão de administrador na GK-19
    E a verificação administrativa demora na GK-19
    Quando abro a administração na GK-19
    Então vejo o carregamento administrativo na GK-19
    E vejo a administração autorizada na GK-19
