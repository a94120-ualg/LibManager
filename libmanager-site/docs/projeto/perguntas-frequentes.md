---
sidebar_position: 4
sidebar_label: Perguntas frequentes
description: Respostas às dúvidas mais comuns
---

# Perguntas frequentes

## Como entro como bibliotecário?

Escolhe **Bibliotecário** no ecrã de entrada e usa o número `1` e a palavra-passe `admin`.

## Onde ficam guardados os dados?

No ficheiro `libmanager.db`, criado no primeiro arranque. Está no `.gitignore`, por isso cada pessoa tem a sua base de dados local.

## Como recomeço do zero?

Apaga o ficheiro `libmanager.db`. Na próxima execução, é criado de novo.

## Porque é que não consigo registar um empréstimo?

Um empréstimo é recusado se o sócio tiver multas por pagar, se não houver exemplares disponíveis ou se o sócio tiver atingido o seu limite de livros.

## Porque é que a renovação foi recusada?

Porque o livro tem reservas de outros sócios ou porque o sócio tem multas por pagar.

## Como se paga uma multa?

O bibliotecário abre **Atrasos e multas**, escolhe **Registar pagamento** e indica o sócio e a multa.

## Posso reservar um livro que está disponível?

Não. Só se reservam livros sem exemplares disponíveis. Se o livro está disponível, pede-se o empréstimo ao bibliotecário.