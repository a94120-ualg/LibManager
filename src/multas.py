"""
Gestão de atrasos e multas do LibManager.

:Version: 1.0
:Authors: Gabriel Correia Felizardo
"""

from src.bd import ligar
from src.utils import hoje, dias_entre, pedir_inteiro, mostrar_erro

TAXA_DIARIA = 0.10 #: float: valor da multa por cada dia de atraso, em euros.


def calcular_multa(dias_atraso):
    """
    Calcula o valor da multa para um número de dias de atraso.

    :param dias_atraso: dias de atraso na devolução
    :type dias_atraso: int
    :return: valor da multa, em euros
    :rtype: float
    """

    return dias_atraso * TAXA_DIARIA


def procurar_atrasos():
    """
    Procura os empréstimos ativos cujo prazo de devolução já passou.

    :return: linhas dos empréstimos em atraso
    :rtype: list
    """

    ligacao = ligar()
    consulta = (
        "SELECT e.id, e.socio, l.titulo, e.data_prevista "
        "FROM emprestimos e JOIN livros l ON l.isbn = e.isbn "
        "WHERE e.estado = 'ativo' AND e.data_prevista < ? "
        "ORDER BY e.data_prevista"
    )
    atrasos = ligacao.execute(consulta, (hoje(),)).fetchall()
    ligacao.close()
    return atrasos



def listar_atrasos():
    """
    Mostra os empréstimos em atraso.

    Para cada um mostra o sócio, o livro, o prazo e os dias de atraso.
    """

    atrasos = procurar_atrasos()
    if len(atrasos) == 0:
        print("Não há empréstimos em atraso.")
        return
    print(f"{'Sócio':<8}{'Livro':<26}{'Prazo':<12}Dias de atraso")
    for atraso in atrasos:
        dias = dias_entre(atraso["data_prevista"], hoje())
        print(f"{atraso['socio']:<8}{atraso['titulo']:<26}"
              f"{atraso['data_prevista']:<12}{dias}")



def calcular_multas():
    """Mostra a multa correspondente a cada empréstimo em atraso."""
    atrasos = procurar_atrasos()
    if len(atrasos) == 0:
        print("Não há empréstimos em atraso.")
        return
    for atraso in atrasos:
        dias = dias_entre(atraso["data_prevista"], hoje())
        valor = calcular_multa(dias)
        print(f"Sócio {atraso['socio']}: {dias} dias x {TAXA_DIARIA:.2f} € "
              f"= {valor:.2f} €")
        
def gerar_multa(id_emprestimo):
    """
    Cria a multa de um empréstimo devolvido depois do prazo.

    Se a devolução tiver sido dentro do prazo, não cria nenhuma multa.

    :param id_emprestimo: número do empréstimo devolvido
    :type id_emprestimo: int
    """

    ligacao = ligar()
    emprestimo = ligacao.execute(
        "SELECT * FROM emprestimos WHERE id = ?", (id_emprestimo,)
    ).fetchone()
    dias = dias_entre(emprestimo["data_prevista"], emprestimo["data_devolucao"])
    if dias > 0:
        valor = calcular_multa(dias)
        ligacao.execute(
            "INSERT INTO multas (emprestimo, socio, valor) VALUES (?, ?, ?)",
            (id_emprestimo, emprestimo["socio"], valor)
        )
        ligacao.commit()
        print(f"Devolução com {dias} dias de atraso. Multa: {valor:.2f} €.")
    ligacao.close()


def consultar_multas_socio(numero):
    """
    Mostra as multas por pagar de um sócio e o total em dívida.

    :param numero: número do sócio
    :type numero: int
    """

    ligacao = ligar()
    pendentes = ligacao.execute(
        "SELECT id, valor FROM multas WHERE socio = ? AND paga = 0", (numero,)
    ).fetchall()
    ligacao.close()
    if len(pendentes) == 0:
        print("Não tem multas pendentes.")
        return
    total = 0
    for multa in pendentes:
        print(f"Multa {multa['id']}: {multa['valor']:.2f} €")
        total = total + multa["valor"]
    print(f"Total pendente: {total:.2f} €")


def socio_tem_multas(numero):
    """
    Indica se um sócio tem multas por pagar.

    :param numero: número do sócio
    :type numero: int
    :return: True se o sócio tiver pelo menos uma multa por pagar
    :rtype: bool
    """

    ligacao = ligar()
    linha = ligacao.execute(
        "SELECT COUNT(*) AS total FROM multas WHERE socio = ? AND paga = 0",
        (numero,)
    ).fetchone()
    ligacao.close()
    return linha["total"] > 0

def registar_pagamento():
    """
    Marca como paga uma multa de um sócio.

    Pede o número do sócio, mostra as multas por pagar e pede o número
    da multa a pagar.
    """

    numero = pedir_inteiro("Nº de sócio: ")
    if not socio_tem_multas(numero):
        print("O sócio não tem multas por pagar.")
        return
    consultar_multas_socio(numero)
    id_multa = pedir_inteiro("Nº da multa a pagar (0 para voltar): ")
    if id_multa == 0:
        return
    ligacao = ligar()
    cursor = ligacao.execute(
        "UPDATE multas SET paga = 1 WHERE id = ? AND socio = ? AND paga = 0",
        (id_multa, numero)
    )
    ligacao.commit()
    ligacao.close()
    if cursor.rowcount == 0:
        mostrar_erro("Multa não encontrada.")
    else:
        print("Pagamento registado.")


def menu_atrasos():
    """Mostra o menu de atrasos e multas do bibliotecário."""
    opcao = -1
    while opcao != 0:
        print("\n=== Atrasos e multas ===")
        print("1. Listar atrasos")
        print("2. Calcular multas")
        print("3. Registar pagamento")
        print("0. Voltar")
        opcao = pedir_inteiro("Opção: ")
        if opcao == 1:
            listar_atrasos()
        elif opcao == 2:
            calcular_multas()
        elif opcao == 3:
            registar_pagamento()
        elif opcao != 0:
            mostrar_erro("Opção inválida.")