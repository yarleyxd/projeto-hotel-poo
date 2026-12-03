from modelos.quarto import Quarto
from erros import PeriodoInvalidoError

class Luxo(Quarto):
    def __init__(self, numero, capacidade, diaria_base, adicional_luxo):
        super().__init__(numero, capacidade, diaria_base)
        self._adicional_luxo = adicional_luxo

    def calcular_diaria(self, noites):
        if not isinstance(noites, int) or isinstance(noites, bool) or noites <= 0:
            raise PeriodoInvalidoError(noites)
        return (self.diaria_base + self._adicional_luxo) * noites

    def descrever_comodidades(self):
        return "Quarto Luxo: ar-condicionado, frigobar e hidromassagem."