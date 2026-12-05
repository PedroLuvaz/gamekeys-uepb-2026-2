# language: pt
@US-17
Funcionalidade: Biblioteca de chaves do cliente
  Cenário: Cliente vê as chaves por jogo e copia o código
    Dado que tenho chaves entregues na GK-17
    Quando abro minha biblioteca na GK-17
    Então vejo as chaves agrupadas por jogo na GK-17
    Quando copio a primeira chave na GK-17
    Então o código vai para a área de transferência na GK-17

  Cenário: Cópia bloqueada pelo navegador orienta a cópia manual
    Dado que tenho chaves entregues na GK-17
    E o navegador bloqueia a área de transferência na GK-17
    Quando abro minha biblioteca na GK-17
    E copio a primeira chave na GK-17
    Então vejo a orientação para copiar manualmente na GK-17

  Cenário: Biblioteca vazia convida ao catálogo
    Dado que ainda não comprei nada na GK-17
    Quando abro minha biblioteca na GK-17
    Então vejo o convite para o catálogo na GK-17

  Cenário: Visitante precisa entrar
    Dado que não tenho sessão na GK-17
    Quando abro minha biblioteca na GK-17
    Então volto ao login com retorno à biblioteca na GK-17

  Cenário: Sessão expirada no servidor
    Dado que a biblioteca responde sessão expirada na GK-17
    Quando abro minha biblioteca na GK-17
    Então volto ao login com retorno à biblioteca na GK-17

  Cenário: Falha temporária com nova tentativa
    Dado que a biblioteca está indisponível na GK-17
    Quando abro minha biblioteca na GK-17
    Então vejo um erro recuperável na biblioteca na GK-17
    Quando tento carregar a biblioteca novamente na GK-17
    Então vejo as chaves agrupadas por jogo na GK-17

  Cenário: Resposta inconsistente não exibe chaves
    Dado que a biblioteca retorna dados inválidos na GK-17
    Quando abro minha biblioteca na GK-17
    Então vejo um erro recuperável na biblioteca na GK-17

  Cenário: Administrador não usa a biblioteca de cliente
    Dado que tenho uma sessão de administrador na GK-17
    Quando abro minha biblioteca na GK-17
    Então vejo a recusa da biblioteca na GK-17
    E não vejo o menu da biblioteca na GK-17

  Cenário: Consulta em andamento mostra carregamento
    Dado que a biblioteca demora a responder na GK-17
    Quando abro minha biblioteca na GK-17
    Então vejo o carregamento da biblioteca na GK-17
    E vejo as chaves agrupadas por jogo na GK-17
