-- GK-23: leitura paginada do histórico de um cliente, com desempate estável.
create index if not exists idx_pedidos_usuario_criacao
    on vendas.pedidos (usuario_id, criado_em desc, id desc);
