"""
Gestão de reservas de livros do LibManager.

:Versão: 1.0
:Autores: Gabriel Correia Felizardo
"""

from src import livros
from src.bd import ligar
from src.utils import pedir_texto, hoje, mostrar_erro, pedir_inteiro


def reservar_livro(numero):
    """
    Reserva um livro que não tem exemplares disponíveis.

    Mostra um erro se o livro não existir, se estiver disponível ou se o
    sócio já tiver reservado esse livro.

    :param numero: número do sócio que reserva
    :type numero: int
    """

    isbn = pedir_texto("ISBN: ")
    if livros.procurar_livro(isbn) is None:
        mostrar_erro("Livro não encontrado.")
        return
    if livros.exemplares_disponiveis(isbn) > 0:
        mostrar_erro("O livro está disponível. Peça o empréstimo ao bibliotecário.")
        return
    ligacao = ligar()
    existente = ligacao.execute(
        "SELECT id FROM reservas WHERE isbn = ? AND socio = ?", (isbn, numero)
    ).fetchone()
    if existente is not None:
        ligacao.close()
        mostrar_erro("Já tem uma reserva deste livro.")
        return
    ligacao.execute(
        "INSERT INTO reservas (isbn, socio, data) VALUES (?, ?, ?)",
        (isbn, numero, hoje())
    )
    ligacao.commit()
    ligacao.close()
    print("Livro reservado.")


def cancelar_reserva(numero):
    """
    Cancela uma reserva do sócio.

    :param numero: número do sócio
    :type numero: int
    """

    isbn = pedir_texto("ISBN: ")
    ligacao = ligar()
    cursor = ligacao.execute(
        "DELETE FROM reservas WHERE isbn = ? AND socio = ?", (isbn, numero)
    )
    ligacao.commit()
    ligacao.close()
    if cursor.rowcount == 0:
        mostrar_erro("Não tem nenhuma reserva desse livro.")
    else:
        print("Reserva cancelada.")


def menu_reservas(numero):
    """
    Mostra o menu de reservas de um sócio.

    :param numero: número do sócio
    :type numero: int
    """
    
    opcao = -1
    while opcao != 0:
        print("\n=== Reservas ===")
        print("1. Reservar")
        print("2. Cancelar reserva")
        print("0. Voltar")
        opcao = pedir_inteiro("Opção: ")
        if opcao == 1:
            reservar_livro(numero)
        elif opcao == 2:
            cancelar_reserva(numero)
        elif opcao != 0:
            mostrar_erro("Opção inválida.")