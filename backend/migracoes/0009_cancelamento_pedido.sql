-- GK-18: mantém os itens e preços do pedido cancelado sem prender as chaves.
-- A restrição UNIQUE de chave_id continua impedindo duas reservas da mesma chave;
-- PostgreSQL permite vários NULL nessa restrição.
alter table vendas.itens_pedido alter column chave_id drop not null;
