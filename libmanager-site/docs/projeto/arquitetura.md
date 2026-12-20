---
sidebar_position: 1
sidebar_label: Arquitetura
description: Como o código está organizado
---

# Arquitetura

## Estrutura do repositório

```text title="Pastas e ficheiros"
LibManager/
├── main.py
├── src/
│   ├── bd.py
│   ├── utils.py
│   ├── login.py
│   ├── livros.py
│   ├── socios.py
│   ├── emprestimos.py
│   ├── multas.py
│   └── reservas.py
├── docs/             (documentação do código, com o Sphinx)
└── libmanager-site/  (este site, com o Docusaurus)
```

## Módulos

| Módulo | Responsabilidade |
|---|---|
| `main.py` | Cria as tabelas, faz o início de sessão e abre o menu do perfil |
| `bd.py` | Liga à base de dados e cria as tabelas |
| `utils.py` | Leitura na consola, confirmações e datas |
| `login.py` | Credenciais e bibliotecário por defeito |
| `livros.py` | Catálogo, pesquisas e histórico de um livro |
| `socios.py` | Sócios e histórico de leituras |
| `emprestimos.py` | Empréstimos, devoluções, limites e renovações |
| `multas.py` | Atrasos, multas e pagamentos |
| `reservas.py` | Reservas de livros |

## Quem usa quem

- O `emprestimos.py` usa o `livros.py`, o `socios.py` e o `multas.py`.
- O `reservas.py` usa o `livros.py`.
- Todos os módulos usam o `bd.py` e o `utils.py`.