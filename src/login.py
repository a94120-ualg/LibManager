"""
Início de sessão no LibManager.

:Versão: 1.0
:Autores: Gabriel Correia Felizardo
"""

from src.utils import pedir_inteiro, mostrar_erro, pedir_texto
from src.bd import ligar


def iniciar_sessao():
    """
    Mostra o ecrã de entrada e inicia a sessão de um utilizador.

    Pergunta o perfil, o número e a palavra-passe, e repete a pergunta
    se as credenciais estiverem erradas.

    :return: dicionário com as chaves "perfil" e "numero", ou None se o
        utilizador escolher sair
    :rtype: dict
    """

    criar_bibliotecario_por_defeito()
    while True:
        print("\n=== LibManager ===")
        print("Entrar como:")
        print("1. Bibliotecário")
        print("2. Sócio")
        print("0. Sair")
        opcao = pedir_inteiro("Opção: ")
        if opcao == 0:
            return None
        if opcao == 1:
            perfil = "bibliotecario"
        elif opcao == 2:
            perfil = "socio"
        else:
            mostrar_erro("Opção inválida.")
            continue
        numero = pedir_inteiro("Número: ")
        palavra_passe = pedir_texto("Palavra-passe: ")
        if verificar_credenciais(perfil, numero, palavra_passe):
            return {"perfil": perfil, "numero": numero}
        mostrar_erro("Número ou palavra-passe incorretos.")


def criar_bibliotecario_por_defeito():
    """
    Cria o bibliotecário por defeito, se ainda não existir nenhum.

    O bibliotecário criado tem o número 1 e a palavra-passe "admin".
    """
    
    ligacao = ligar()
    linha = ligacao.execute(
        "SELECT COUNT(*) AS total FROM bibliotecarios"
    ).fetchone()
    if linha["total"] == 0:
        ligacao.execute(
            "INSERT INTO bibliotecarios (numero, nome, palavra_passe) "
            "VALUES (1, 'Administrador', 'admin')"
        )
        ligacao.commit()
    ligacao.close()


def verificar_credenciais(perfil, numero, palavra_passe):
    """
    Verifica o número e a palavra-passe de um utilizador.

    :param perfil: "bibliotecario" ou "socio"
    :type perfil: str
    :param numero: número do utilizador
    :type numero: int
    :param palavra_passe: palavra-passe escrita
    :type palavra_passe: str
    :return: True se o número e a palavra-passe existirem nesse perfil
    :rtype: bool
    """

    ligacao = ligar()
    if perfil == "bibliotecario":
        utilizador = ligacao.execute(
            "SELECT numero FROM bibliotecarios "
            "WHERE numero = ? AND palavra_passe = ?", (numero, palavra_passe)
        ).fetchone()
    else:
        utilizador = ligacao.execute(
            "SELECT numero FROM socios WHERE numero = ? AND palavra_passe = ?",
            (numero, palavra_passe)
        ).fetchone()
    ligacao.close()
    return utilizador is not None