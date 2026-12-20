# LibManager

Aplicação de consola em *Python* para a gestão de uma biblioteca.

UC Ambientes de Desenvolvimento Colaborativo.

## Elementos do grupo

- Gabriel Correia Felizardo
- David Pires Batista
- Daniel Gonçalo Kryvoruchko Balhote
- Francisco Sequeira Caetano Paulos

## Funcionalidades

- **Bibliotecário:** gere livros, sócios e empréstimos, controla atrasos e multas e aprova pedidos de renovação.
- **Sócio:** pesquisa livros, consulta os seus empréstimos e multas, pede renovações e faz reservas.

## Requisitos

*Python* 3.10 ou superior. Não é preciso instalar mais nada.

## Utilização

```bash
python main.py
```

No primeiro arranque é criada a base de dados `libmanager.db`. O bibliotecário por defeito é o número `1`, com a palavra-passe `admin`.


## Documentação

- **Site do projeto:** [https://a94120-ualg.github.io/LibManager/](https://a94120-ualg.github.io/LibManager/)
- **Documentação do código (Sphinx):** [Pasta docs/ do repositório](docs/)

A documentação do código está na pasta `docs/` (*Sphinx*) e o site na pasta `libmanager-site/` (*Docusaurus*). Para os gerar ou executar são precisos o *Sphinx* e o *Node.js* 20 ou superior.

### Gerar a documentação do código

```bash
pip install sphinx sphinx-rtd-theme
cd docs
make html
```

O resultado fica em `docs/_build/html/`. Para consultar a documentação, abre o ficheiro `index.html` no navegador.

### Executar o site localmente

```bash
cd libmanager-site
npm install
npm start
```