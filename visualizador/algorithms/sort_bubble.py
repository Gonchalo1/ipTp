# Contrato: init(vals), step() -> {"a": int, "b": int, "swap": bool, "done": bool}

items = []
n = 0
i = 0
j = 0

def init(vals):
    global items, n, i, j
    items = list(vals)   # Copia de la lista
    n = len(items)       # Cantidad de elementos
    i = 0                # Pasada actual
    j = 0                # Comparación dentro de la pasada

def step():
    global items, n, i, j
    
    # Si ya terminamos todas las pasadas
    if i >= n - 1:
        return {"done": True}

    # 1) Elegir índices a y b
    a = j
    b = j + 1
    swap = False
    
    # 2) Comparación e intercambio si corresponde
    if items[a] > items[b]:
        items[a], items[b] = items[b], items[a]
        swap = True
    
    # 3) Avanzar punteros
    j += 1

    # Si j llega al final de la pasada
    if j >= n - 1 - i:
        j = 0    # reiniciar j
        i += 1   # avanzar pasada

    # 4) Devolver el resultado del paso
    return {
        "a": a,
        "b": b,
        "swap": swap,
        "done": False
    }
