"""
Funções auxiliares de leitura na consola e de tratamento de datas.

:Versão: 1.0
:Autores: Gabriel Correia Felizardo
"""
from datetime import datetime, timedelta

FORMATO_DATA = "%Y-%m-%d" #: str: formato das datas guardadas como texto


def mostrar_erro(mensagem):
    """
    Mostra uma mensagem de erro, precedida de "Erro:".

    :param mensagem: texto do erro, começado por maiúscula
    :type mensagem: str
    """

    print("Erro: " + mensagem)


def pedir_texto(mensagem):
    """
    Pede um texto ao utilizador, repetindo enquanto estiver vazio.

    :param mensagem: pergunta a mostrar
    :type mensagem: str
    :return: o texto escrito, sem espaços no início e no fim
    :rtype: str
    """

    texto = input(mensagem).strip()
    while texto == "":
        mostrar_erro("O valor não pode estar vazio.")
        texto = input(mensagem).strip()
    return texto


def pedir_texto_ou_manter(mensagem, valor_atual):
    """
    Pede um texto, mantendo o valor atual se o utilizador carregar Enter.

    :param mensagem: nome do campo a mostrar
    :type mensagem: str
    :param valor_atual: valor devolvido se nada for escrito
    :type valor_atual: str
    :return: o texto escrito ou o valor atual
    :rtype: str
    """

    texto = input(mensagem + " [" + str(valor_atual) + "]: ").strip()
    if texto == "":
        return valor_atual
    return texto


def pedir_inteiro(mensagem):
    """
    Pede um número inteiro não negativo, repetindo enquanto for inválido.

    :param mensagem: pergunta a mostrar
    :type mensagem: str
    :return: o número escrito
    :rtype: int
    """

    while True:
        valor = input(mensagem).strip()
        if valor.isdigit():
            return int(valor)
        mostrar_erro("Introduza um número inteiro.")


def pedir_data(mensagem):
    """
    Pede uma data no formato AAAA-MM-DD, repetindo enquanto for inválida.

    :param mensagem: pergunta a mostrar
    :type mensagem: str
    :return: a data escrita, como texto
    :rtype: str
    """

    while True:
        texto = input(mensagem).strip()
        try:
            datetime.strptime(texto, FORMATO_DATA)
            return texto
        except ValueError:
            mostrar_erro("A data é inválida. Use o formato AAAA-MM-DD.")


def confirmar(mensagem):
    """
    Pede uma confirmação (s/n), repetindo enquanto a resposta for inválida.

    :param mensagem: pergunta a mostrar
    :type mensagem: str
    :return: True se a resposta for "s" e False se for "n"
    :rtype: bool
    """

    resposta = input(mensagem + " (s/n): ").strip().lower()
    while resposta != "s" and resposta != "n":
        mostrar_erro("Responda com s ou n.")
        resposta = input(mensagem + " (s/n): ").strip().lower()
    return resposta == "s"


def hoje():
    """
    Devolve a data de hoje.

    :return: a data de hoje no formato AAAA-MM-DD
    :rtype: str
    """

    return datetime.now().strftime(FORMATO_DATA)


def somar_dias(data, dias):
    """
    Soma dias a uma data.

    :param data: data inicial, no formato AAAA-MM-DD
    :type data: str
    :param dias: número de dias a somar (pode ser negativo)
    :type dias: int
    :return: a nova data, no formato AAAA-MM-DD
    :rtype: str
    """

    nova_data = datetime.strptime(data, FORMATO_DATA) + timedelta(days=dias)
    return nova_data.strftime(FORMATO_DATA)

def dias_entre(data_inicial, data_final):
    """
    Calcula o número de dias entre duas datas.

    :param data_inicial: primeira data, no formato AAAA-MM-DD
    :type data_inicial: str
    :param data_final: segunda data, no formato AAAA-MM-DD
    :type data_final: str
    :return: dias de diferença (negativo se a segunda data for anterior)
    :rtype: int
    """
    
    inicio = datetime.strptime(data_inicial, FORMATO_DATA)
    fim = datetime.strptime(data_final, FORMATO_DATA)
    return (fim - inicio).days