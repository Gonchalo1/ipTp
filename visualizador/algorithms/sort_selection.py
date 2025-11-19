# Contrato: init(vals), step() -> {"a": int, "b": int, "swap": bool, "done": bool}

items = []
n = 0
i = 0          # cabeza de la parte no ordenada
j = 0          # cursor que recorre y busca el mínimo
min_idx = 0    # índice del mínimo de la pasada actual
fase = "buscar"  # "buscar" | "swap"

def init(vals):
    global items, n, i, j, min_idx, fase
    items = list(vals)
    n = len(items)
    i = 0
    j = i + 1
    min_idx = i
    fase = "buscar"

def step():
    # TODO:
    global items, n,i,j,min_idx,fase 
    # - Fase "buscar": comparar j con min_idx, actualizar min_idx, avanzar j.
    if fase == "buscar":
        if items[j]< items[min_idx]:
            min_idx=j
        j_actual=j
        j=j+1
    #   Devolver {"a": min_idx, "b": j_actual, "swap": False, "done": False}.
    
    #   Al terminar el barrido, pasar a fase "swap".
        if j==n:
             fase = "swap"
        return{"a":min_idx,"b":j_actual,"swap": False,"done": False}    
    # - Fase "swap": si min_idx != i, hacer ese único swap y devolverlo.
    if fase=="swap":
        hubo_swap=(min_idx!=i)
        if hubo_swap:
            items[i],items[min_idx]=items[min_idx],items[i]
        fase = "avanzar"
        return{"a":i,"b":min_idx,"swap":hubo_swap,"done":False}

    #   Luego avanzar i, reiniciar j=i+1 y min_idx=i, volver a "buscar".
    if fase=="avanzar":
        i=i+1
        if i == n-1:
            return{"done":True}
    j=i+1
    min_idx=i
    fase= "buscar"
    return{"a":i,"b":min_idx,"swap":False,"done":False}
    #return {"done": True}

    # Cuando i llegue al final, devolvé {"done": True}.
    #if i== n-1:
        #return {"done": True}
    return{"done":True}