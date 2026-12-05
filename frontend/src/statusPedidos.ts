import type { StatusDoPedido } from "./api";

export const NOME_DO_STATUS: Record<StatusDoPedido, string> = {
  aguardando_pagamento: "Aguardando pagamento",
  pago: "Pago",
  entregue: "Entregue",
  cancelado: "Cancelado",
};
