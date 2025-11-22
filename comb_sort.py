def comb_sort(arr):
    """
    Implementação do algoritmo Comb Sort.
    Ordena a lista 'arr' in-place em ordem crescente.
    """
    n = len(arr)          # Tamanho da lista
    gap = n               # Gap inicial começa como o tamanho da lista
    shrink = 1.3          # Fator de encolhimento do gap (empírico)
    swapped = True        # Flag para saber se houve troca na passada

    # Continua enquanto gap > 1 ou ainda houver trocas ocorrendo
    while gap > 1 or swapped:
        # Atualiza o gap
        gap = int(gap / shrink)
        if gap < 1:
            gap = 1

        swapped = False   # Assume inicialmente que não haverá trocas

        # Percorre a lista comparando elementos separados pelo gap
        i = 0
        while i + gap < n:
            if arr[i] > arr[i + gap]:
                # Troca de posição se estiverem fora de ordem
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True
            i += 1        # Avança para o próximo par com distância 'gap'
