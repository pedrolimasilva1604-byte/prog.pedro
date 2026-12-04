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
        j = j - 1
        whilej >= 0 and lista[j] > lista[atual]:
            lista[atual] = lista[j] 
            lista[j] = lista[atual]

    """Insira cada proximo valor na posicao certa do trecho ja ordenado.
    Devolve uma copia; nao altera a entrada."""
    pass


def quicksort(lista):
    """(Desafio) Quicksort recursivo, separando menores, iguais e maiores
    que o pivo. Devolve uma copia."""
    pass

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
        
        

    """Maior soma de um trecho consecutivo de tamanho k (1 <= k <= n).
    Atualize a janela sem somar tudo de novo."""
    pass


def conta_janelas_acima(lista, k, limite):
    """(Desafio) Quantas janelas consecutivas de tamanho k tem soma
    ESTRITAMENTE maior que limite. Atualize a soma em tempo constante."""
    pass


# ---------- Bloco 3: contagem por chave ----------

def conta_frequencias(lista):
    """Dicionario com a frequencia de cada valor."""
    pass


def mais_frequente(lista):
    """Valor mais frequente; em empate, o que apareceu primeiro.
    Lista nao vazia."""
    pass


def primeiro_unico(lista):
    """Primeiro valor que aparece uma unica vez, ou None. Use dicionario."""
    pass
