from models.recomendacao import Recomendacao
from services.calagem import Calagem

class Recomendador:

    def recomendar(self, analise):

        resultado = Recomendacao()

        resultado.calcario = Calagem().calcular(
            analise.ctc,
            analise.v,
            70,
            85
        )

        return resultado