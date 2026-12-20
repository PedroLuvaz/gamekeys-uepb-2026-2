# GK-22 e GK-51 — Cadastro de chaves em lote, tudo ou nada

`POST /administracao/jogos/{jogo_id}/chaves/lote` exige JWT de **administrador**
(dependência `administrador_atual` da GK-19) e recebe o texto colado na tela, com
uma chave por linha:

```json
{ "codigos": "CHAVE-0001\nCHAVE-0002\nCHAVE-0003" }
```

Regra decidida pelo PO em 13/12/2026 (comentário na GK-74): **se qualquer chave
estiver repetida no próprio lote ou já existir no sistema, o lote inteiro é
recusado**. Nenhuma chave é gravada, o estoque não muda e a resposta aponta a
linha de cada problema. Essa regra substitui o cenário antigo da GK-22 que mandava
ignorar as repetidas.

| HTTP | Resultado |
| --- | --- |
| 201 | Lote gravado inteiro: `{"jogo_id": 9, "cadastradas": 3, "chaves_disponiveis": 13}` |
| 401 | Sessão ausente, inválida ou expirada |
| 403 | Conta sem perfil de administrador ("Esta área é exclusiva de administradores.") |
| 404 | Jogo inexistente |
| 409 | Chave repetida no lote ou já cadastrada. Corpo: `detail` (mensagem) e `problemas` (`linha`, `motivo`) |
| 422 | Lote vazio, com mais de 1000 chaves, chave com mais de 200 caracteres ou campo extra |
| 503 | Banco indisponível ou falha no meio da gravação. "Nenhuma chave foi gravada." |

Exemplo de 409:

```json
{
  "detail": "Lote recusado: problema nas linhas 2, 4. Nenhuma chave foi gravada.",
  "problemas": [
    { "linha": 2, "motivo": "Chave já cadastrada no sistema." },
    { "linha": 4, "motivo": "Chave repetida no próprio lote (igual à linha 1)." }
  ]
}
```

## Como a regra é garantida

- **Linhas:** espaços nas pontas são removidos e linhas em branco são ignoradas,
  mas a numeração segue o texto colado, para a mensagem apontar a linha que o
  administrador vê.
- **Transação única:** o serviço `app/servicos/chaves_em_lote.py` bloqueia o jogo
  com `FOR UPDATE`, confere as chaves já existentes e insere o lote inteiro com um
  só `INSERT ... SELECT unnest(...)`. Qualquer erro desfaz tudo.
- **Unicidade no banco:** `catalogo.chaves.codigo` já é `unique` desde a migração
  `0004`. Se outro lote gravar a mesma chave entre a conferência e a inserção, o
  banco recusa, a transação é desfeita e a API responde 409. **Não há migração
  nova**, então a homologação não precisa de ajuste no Neon.
- **Estoque calculado:** o gatilho `catalogo.sincronizar_estoque_chaves` soma cada
  chave `disponivel` inserida na mesma transação; o serviço não digita estoque.
- **Limites:** até 1000 chaves por lote e 200 caracteres por chave (o mesmo
  `check` da tabela). O driver GK-74 mede 500 chaves.

## Interface (GK-203)

Na página **Administração** (`/administracao`), abaixo da confirmação de acesso,
o bloco "Cadastrar chaves em lote" tem:

- a lista de jogos do catálogo;
- a área de texto com contagem das chaves;
- o botão "Cadastrar lote".

Sem jogo ou sem chaves, a tela avisa e não chama a API. No sucesso, mostra quantas
chaves entraram e o estoque atual, e limpa o campo. Na recusa, mostra a mensagem e
a linha de cada problema e **mantém o texto** para correção. Sessão expirada volta
ao login com retorno à administração.

Limitação: a lista de jogos usa o catálogo público, então só aparecem jogos ativos.
A listagem administrativa com jogos inativos é da GK-21.

## Rastreabilidade

- Testes de banco: `backend/tests/test_chaves_em_lote_banco.py`.
  - Lote válido de 50 e de 500 chaves (até 5 s).
  - Linhas em branco.
  - Repetida interna.
  - Repetida interna e já cadastrada na mesma resposta.
  - Cenário do driver GK-74: 500 chaves, linha 250 já existente, 0 gravadas, até 5 s.
  - Falha injetada no meio da gravação, com rollback total.
  - Dois lotes simultâneos com a mesma chave: só um grava.
  - Lote inválido, campo extra e jogo inexistente.
  - Cliente (403) e visitante (401).
- Inventário de titularidade (GK-49): a rota está no
  `backend/tests/test_titularidade_gk49.py` e é exercitada pelo cliente errado.
- Interface: `frontend/cypress/e2e/chaves-em-lote.feature`.

A implementação é do Pedro. Pela regra de independência do Plano de QA R3, a
validação é do Wagner (GK-204 e GK-206) e a medição do driver é do Rodrigo
(GK-207). O aceite é do PO. Este contrato não declara a DoD concluída.
