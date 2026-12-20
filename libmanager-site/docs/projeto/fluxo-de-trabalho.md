---
sidebar_position: 3
sidebar_label: Fluxo de trabalho
description: Como o grupo trabalhou com Git e GitHub
---

# Fluxo de trabalho

O projeto foi desenvolvido por quatro pessoas, com *Git* e *GitHub*.

## Os ramos

| Ramo | Função |
|---|---|
| `main` | Versão final |
| `release_candidate` | Versão em preparação, onde se testa |
| `development` | Integração do trabalho de todos |
| `feature/tema` | Trabalho de uma pessoa, apagado depois do *merge* |

```text title="O caminho de cada alteração"
feature/tema  →  development  →  release_candidate  →  main
```

## Passo a passo

1. Atualizar o `development`.
2. Criar um ramo `feature/tema`.
3. Fazer *commits* pequenos, com a referência ao *issue*.
4. Enviar o ramo e abrir um *pull request* para `development`.
5. Um colega revê, comenta e aprova.
6. Fazer o *merge* e apagar o ramo.

```bash title="Os comandos de um ramo"
git switch development
git pull origin development
git switch -c feature/<tema>
git add ficheiro.py
git commit -m "Adiciona registo de livros (refs #4)"
git push -u origin feature/<tema>
```

:::info Mensagens de commit
Em português, no presente, e com o *issue* no fim: `Adiciona registo de livros (refs #4)`.
:::

## Regras da equipa

- [x] Ninguém faz *push* direto para `main` nem para `development`.
- [x] Todo o trabalho entra por *pull request*.
- [x] Cada *pull request* é revisto por outra pessoa.
- [x] Os *issues* fecham no *pull request* final para o `main`.

## Quem revê quem

| Autor | Revisor |
|---|---|
| Gabriel | David |
| David | Daniel |
| Daniel | Francisco |
| Francisco | Gabriel |

