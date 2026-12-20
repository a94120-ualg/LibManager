---
sidebar_position: 2
sidebar_label: Base de dados
description: As tabelas e as regras da base de dados
---

# Base de dados

*SQLite*, ficheiro `libmanager.db`, criado no primeiro arranque. As datas são texto no formato `AAAA-MM-DD`.

## Tabelas

| Tabela | Colunas |
|---|---|
| `livros` | `isbn`, `titulo`, `autor`, `genero`, `ano`, `exemplares` |
| `socios` | `numero`, `nome`, `contacto`, `palavra_passe`, `limite_livros` |
| `bibliotecarios` | `numero`, `nome`, `palavra_passe` |
| `emprestimos` | `id`, `isbn`, `socio`, `data_emprestimo`, `data_prevista`, `data_devolucao`, `estado` |
| `pedidos_renovacao` | `id`, `emprestimo`, `data_pedido`, `estado` |
| `reservas` | `id`, `isbn`, `socio`, `data` |
| `multas` | `id`, `emprestimo`, `socio`, `valor`, `paga` |

## Relações

- Os empréstimos, as reservas e as multas ligam-se aos **sócios** e aos **livros** (ou ao empréstimo) por chaves estrangeiras.
- Os pedidos de renovação ligam-se a um **empréstimo**.

:::info
As chaves estrangeiras estão ativas, por isso a base de dados recusa apagar um livro ou um sócio com registos associados.
:::


## Regras

- Exemplares disponíveis = exemplares **menos** os empréstimos ativos.
- Prazo de empréstimo: **14 dias**. Cada renovação aprovada soma mais 14.
- Multa: **0,10 €** por dia de atraso.
- Um sócio com multas por pagar não pode requisitar livros.