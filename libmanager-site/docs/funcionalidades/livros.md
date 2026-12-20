---
sidebar_position: 1
sidebar_label: Livros
description: Como gerir o catálogo de livros no LibManager
---
# Livros

O módulo de livros trata do catálogo: o bibliotecário gere os livros e o sócio pesquisa-os.

## Bibliotecário

No menu **Livros** estão estas opções:

| Opção | O que faz |
|---|---|
| Adicionar | Regista um livro (título, autor, ISBN, género, ano e exemplares) |
| Editar | Altera os dados de um livro |
| Remover | Remove um livro, depois de confirmação |
| Listar | Mostra o catálogo, com os exemplares disponíveis |
| Ver histórico | Mostra os empréstimos já feitos de um livro |

:::warning
Não é possível adicionar dois livros com o mesmo ISBN, nem remover um livro com empréstimos ou reservas.
:::

## Sócio

O menu **Pesquisar livros** procura por:

1. **título** (basta parte do título);
2. **autor** (basta parte do nome);
3. **género**.

```text title="Exemplo de resultado"
ISBN            Título                    Autor                 Género      Disponíveis
978-972-0001    Os Maias                  Eça de Queirós        Romance     3
```



## Como se calcula a disponibilidade

A disponibilidade de um livro corresponde ao número de exemplares totais menos os exemplares que estão atualmente emprestados.

Apenas são considerados os empréstimos com estado `ativo`. Quando um empréstimo é devolvido, deixa de ser contabilizado e o exemplar volta a estar disponível.

**Fórmula:**

Disponíveis = Exemplares totais − Empréstimos ativos

## Limitações

A pesquisa só ignora maiúsculas em letras **sem acento**.