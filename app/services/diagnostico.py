class Diagnostico:

    def classificar_fosforo(self, p):

        if p < 5:
            return "Muito Baixo"

        elif p < 10:
            return "Baixo"

        elif p < 18:
            return "Médio"

        elif p < 30:
            return "Bom"

        else:
            return "Muito Bom"