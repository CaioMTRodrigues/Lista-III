def existe_par_com_soma(lista, alvo):
    """
    Verifica se existe algum par de elementos em 'lista'
    cuja soma seja igual a 'alvo'.
    Retorna True se existir, False caso contrário.
    """
    vistos = set()  # Conjunto para guardar elementos já percorridos

    for x in lista:
        complemento = alvo - x
        if complemento in vistos:
            # Encontramos um par (x, complemento) que soma o alvo
            return True
        # Se não encontrou, guarda x para futuras comparações
        vistos.add(x)

    # Se percorreu toda a lista e não encontrou par
    return False
