---
sidebar_position: 3
sidebar_label: Empréstimos
description: Empréstimos, devoluções e renovações
---

# Empréstimos e renovações

## Registar um empréstimo

O bibliotecário indica o número do sócio e o ISBN do livro.

O empréstimo é **recusado** se:

- o sócio ou o livro não existirem;
- o sócio tiver multas por pagar;
- não houver exemplares disponíveis;
- o sócio tiver atingido o seu limite de livros (3 por defeito).

:::info
O prazo de devolução é de **14 dias**.
:::

## Devolver e cancelar

```text title="Exemplo de devolução"
Opção: 2
ISBN: 978-972-0001
Nº de sócio: 1
Devolução registada. O livro está novamente disponível.
```

Um empréstimo registado por engano pode ser **cancelado**. O bibliotecário pode também alterar o limite de livros de cada sócio.

## Renovações

A renovação não é automática: é **pedida pelo sócio** e **decidida pelo bibliotecário**.

| Passo | Quem | O que acontece |
|---|---|---|
| 1 | Sócio | Pede a renovação de um empréstimo |
| 2 | Bibliotecário | Vê os pedidos pendentes |
| 3 | Bibliotecário | Aprova ou recusa |
| 4 | Sócio | Consulta o estado do pedido |

Ao aprovar, a data de devolução aumenta 14 dias.

:::warning
A renovação é recusada se o livro tiver reservas de outros sócios ou se o sócio tiver multas por pagar.
:::