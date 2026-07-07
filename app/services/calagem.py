class Calagem:

    def calcular(self, ctc, v1, v2, prnt):

        if v2 <= v1:
            return 0

        nc = (ctc * (v2 - v1) / 100) * (100 / prnt)

        return round(nc, 2)