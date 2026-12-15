# FALHAS — le-sua-mente

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 15/12/2026 | medidor e previsor só entendiam pedidos em português; o guia EN/ES prometia medir o pedido do leitor (revisores EN/ES reprovaram) | vocabulário EN/ES em `mente/dados.py` + 2 testes + aviso "respostas em português" no guia | prompt |
| 15/12/2026 | teste da trava esperava "só rascunho" e o medidor achou primeiro "so rascunho" | teste aceita as duas formas | prompt |
