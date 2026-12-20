---
sidebar_position: 4
sidebar_label: Multas e reservas
description: Atrasos, multas e reservas de livros
---

# Multas e reservas

## Atrasos e multas

Quando um livro é devolvido depois do prazo, é gerada uma multa de **0,10 € por dia de atraso**.

```python title="src/multas.py (excerto)"
TAXA_DIARIA = 0.10


def calcular_multa(dias_atraso):
    return dias_atraso * TAXA_DIARIA
```

| Quem | O que faz |
|---|---|
| Bibliotecário | Lista os atrasos, calcula as multas e regista os pagamentos |
| Sócio | Consulta as suas multas pendentes |

:::danger
Um sócio com multas por pagar **não pode requisitar livros** até a multa ser paga.
:::

## Reservas

1. O sócio só pode reservar um livro **sem exemplares disponíveis**.
2. Não pode reservar o mesmo livro duas vezes.
3. Pode cancelar a reserva quando quiser.

> Se um livro tem reservas de outros sócios, as renovações desse livro são recusadas.