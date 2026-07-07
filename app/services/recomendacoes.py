def calcular_calagem(ctc, v1, v2, prnt):

    nc = (ctc * (v2 - v1) / 100) * (100 / prnt)

    return round(nc,2)