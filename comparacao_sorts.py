import random
import time
import sys
from typing import List, Callable, Dict

import matplotlib.pyplot as plt

# Aumenta o limite de recursão para o QuickSort lidar com listas grandes
sys.setrecursionlimit(1_000_000)


# ---------------------------
# Implementações de ordenação
# ---------------------------

def bubble_sort(arr: List[int]) -> None:
    n = len(arr)
    for i in range(n):
        trocou = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                trocou = True
        if not trocou:
            break


def selection_sort(arr: List[int]) -> None:
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]


def insertion_sort(arr: List[int]) -> None:
    for i in range(1, len(arr)):
        chave = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > chave:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = chave


def merge_sort(arr: List[int]) -> None:
    if len(arr) > 1:
        meio = len(arr) // 2
        esquerda = arr[:meio]
        direita = arr[meio:]

        merge_sort(esquerda)
        merge_sort(direita)

        i = j = k = 0

        while i < len(esquerda) and j < len(direita):
            if esquerda[i] <= direita[j]:
                arr[k] = esquerda[i]
                i += 1
            else:
                arr[k] = direita[j]
                j += 1
            k += 1

        while i < len(esquerda):
            arr[k] = esquerda[i]
            i += 1
            k += 1

        while j < len(direita):
            arr[k] = direita[j]
            j += 1
            k += 1


def quick_sort(arr: List[int]) -> None:
    """QuickSort com mediana de três para escolher o pivô."""

    def mediana_de_tres(lo, hi):
        mid = (lo + hi) // 2
        a, b, c = arr[lo], arr[mid], arr[hi]
        # Retorna o índice da mediana entre lo, mid e hi
        if a <= b <= c or c <= b <= a:
            return mid
        elif b <= a <= c or c <= a <= b:
            return lo
        else:
            return hi

    def _quicksort(lo, hi):
        if lo >= hi:
            return

        # Escolhe pivô pela mediana de três
        pivo_idx = mediana_de_tres(lo, hi)
        arr[pivo_idx], arr[hi] = arr[hi], arr[pivo_idx]
        pivo = arr[hi]

        i = lo
        for j in range(lo, hi):
            if arr[j] < pivo:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
        arr[i], arr[hi] = arr[hi], arr[i]

        _quicksort(lo, i - 1)
        _quicksort(i + 1, hi)

    _quicksort(0, len(arr) - 1)


def heap_sort(arr: List[int]) -> None:
    """Heap Sort para comparar com os demais."""
    n = len(arr)

    def heapify(n, i):
        maior = i
        esq = 2 * i + 1
        dir_ = 2 * i + 2

        if esq < n and arr[esq] > arr[maior]:
            maior = esq
        if dir_ < n and arr[dir_] > arr[maior]:
            maior = dir_

        if maior != i:
            arr[i], arr[maior] = arr[maior], arr[i]
            heapify(n, maior)

    # Constrói o heap máximo
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    # Extrai elementos do heap
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(i, 0)


def comb_sort(arr: List[int]) -> None:
    """Algoritmo Comb Sort (da questão 2)."""
    n = len(arr)
    gap = n
    shrink = 1.3
    swapped = True

    while gap > 1 or swapped:
        gap = int(gap / shrink)
        if gap < 1:
            gap = 1

        swapped = False
        i = 0
        while i + gap < n:
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True
            i += 1


# ---------------------------
# Função de medição de tempo
# ---------------------------

def medir_tempo(alg: Callable[[List[int]], None], dados: List[int]) -> float:
    copia = dados.copy()
    inicio = time.perf_counter()
    alg(copia)
    fim = time.perf_counter()
    return fim - inicio


def main():
    tamanhos = [1_000, 10_000, 20_000, 30_000, 40_000, 50_000]

    algoritmos: Dict[str, Callable[[List[int]], None]] = {
        "Bubble": bubble_sort,
        "Selection": selection_sort,
        "Insertion": insertion_sort,
        "Merge": merge_sort,
        "Quick (mediana3)": quick_sort,
        "Heap": heap_sort,
        "Comb": comb_sort,
    }

    tempos_random: Dict[str, List[float]] = {nome: [] for nome in algoritmos}
    tempos_decrescente: Dict[str, float] = {}

    # ---------------------
    # Listas aleatórias
    # ---------------------
    for n in tamanhos:
        print(f"\n--- Medindo tempo para n = {n} (lista aleatória) ---")
        dados = [random.randint(0, 1_000_000) for _ in range(n)]
        for nome, func in algoritmos.items():
            t = medir_tempo(func, dados)
            tempos_random[nome].append(t)
            print(f"{nome:<15} -> {t:.4f} segundos")

    # ---------------------
    # Lista decrescente com 50.000 elementos
    # ---------------------
    n = 50_000
    print(f"\n--- Medindo tempo para n = {n} (lista decrescente) ---")
    dados_dec = list(range(n, 0, -1))  # [50000, 49999, ..., 1]
    for nome, func in algoritmos.items():
        t = medir_tempo(func, dados_dec)
        tempos_decrescente[nome] = t
        print(f"{nome:<15} -> {t:.4f} segundos")

    # ---------------------
    # Plot dos tempos (listas aleatórias)
    # ---------------------
    plt.figure()
    for nome, tempos in tempos_random.items():
        plt.plot(tamanhos, tempos, marker="o", label=nome)

    plt.xlabel("Tamanho da lista (n)")
    plt.ylabel("Tempo (s)")
    plt.title("Comparação de algoritmos de ordenação (listas aleatórias)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # ---------------------
    # Plot dos tempos (lista decrescente 50.000)
    # ---------------------
    plt.figure()
    nomes_alg = list(tempos_decrescente.keys())
    valores = list(tempos_decrescente.values())
    plt.bar(nomes_alg, valores)
    plt.xlabel("Algoritmo")
    plt.ylabel("Tempo (s)")
    plt.title("Tempo em lista decrescente (n = 50.000)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
