"""Lista B - ordenacao, dois indices e janela, contagem por chave.

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

Nos exercicios de ordenacao, NAO use sorted() nem list.sort().
Onde o enunciado pede lista nova, preserve a lista recebida.
bubble_sort e selection_sort devolvem (lista_ordenada, comparacoes, trocas),
o mesmo contrato da aula05.
"""
# ---------- Bloco 1: ordenacao ----------

def passagem_bubble(lista):
    for fim in range(len(lista) - 1, 0, -1):
        for j in range(fim):
            if(lista[j] > lista[j + 1]):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    return lista

def bubble_sort(lista):
    comparacoes = 0
    trocas = 0
    for fim in range(len(lista) - 1, 0, -1):
        trocou = False                                """A IA falou que era melhor usar uma variavel de controle trocou"""
        for j in range(fim):
            comparacoes += 1
            if(lista[j] > lista[j + 1]):
                 lista[j], lista[j + 1] = lista[j + 1], lista[j]
                 trocas += 1
            trocou = True
        
        if not trocou:
            break
    return lista, comparacoes, trocas 

def selection_sort(lista):
    comparacoes = 0
    trocas = 0
    for i in range(len(lista)):
        menor = i
        for j in range(i + 1, len(lista)):
            comparacoes += 1
            if lista[j] < lista[menor]:
                menor = j
        if(menor != i):
            lista[menor], lista[i] = lista[i], lista[menor]
            trocas += 1 

    return lista, comparacoes, trocas


def insertion_sort(lista):
    for i in range(1, len(lista)):
        atual = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > atual:
            lista[j + 1] = lista[j]
            j = j - 1

        lista[j + 1] = atual

    return lista


def quicksort(lista):
    if len(lista) <= 1:
        return lista.copy()
    pivo = lista[len(lista) // 2]
    menores = []
    iguais = []
    maiores = []
    for valor in lista:
        if valor < pivo:
            menores.append(valor)
        elif valor == pivo:
            iguais.append(valor)
        else:
            maiores.append(valor)

    return quicksort(menores) + iguais + quicksort(maiores)

# ---------- Bloco 2: dois indices e janela ----------

def eh_palindromo(texto):
    esquerda = 0
    direita = len(texto) - 1

    while esquerda <= direita:
        if (texto[esquerda] != texto[direita]):
            return False
        direita -= 1
        esquerda += 1
    return True

def par_que_soma(lista, alvo):
    soma = 0
    i = 0
    j = len(lista) - 1
    while i < j:
        soma = lista[i] + lista[j]
        if soma > alvo:
            j -= 1
        elif soma < alvo:
            i += 1
        else:
            return (lista[i], lista[j])

    return (-1, -1)

def remove_repetidos_ordenada(lista):
    lista_nova = []
    for valor in range(len(lista) - 1):
        if lista[valor] != lista[valor + 1]:
            lista_nova.append(lista[valor])
    lista_nova.append(lista[-1])        
    return lista_nova


def soma_maxima_janela(lista, k):
    soma = 0
    for i in range(k):
        soma = soma + lista[i]
    maior = soma
    for fim in range(k, len(lista)):
        soma = soma + lista[fim] - lista[fim - k]
        if soma > maior:
            maior = soma

    return maior


def conta_janelas_acima(lista, k, limite):
    soma = 0
    for i in range(k):
        soma = soma + lista[i]
    quantidade = 0
    if soma > limite:
        quantidade = quantidade + 1
    for fim in range(k, len(lista)):
        soma = soma + lista[fim] - lista[fim - k]
        if soma > limite:
            quantidade = quantidade + 1

    return quantidade


def conta_frequencias(lista):
    frequencias = {}
    for valor in lista:
        if valor in frequencias:
            frequencias[valor] = frequencias[valor] + 1
        else:
            frequencias[valor] = 1

    return frequencias


def mais_frequente(lista):
    frequencias = conta_frequencias(lista)
    melhor = lista[0]
    for valor in lista:
        if frequencias[valor] > frequencias[melhor]:
            melhor = valor

    return melhor


def primeiro_unico(lista):
    frequencias = conta_frequencias(lista)
    for valor in lista:
        if frequencias[valor] == 1:
            return valor

    return None