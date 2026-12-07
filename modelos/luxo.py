from modelos.quarto import Quarto

class Luxo(Quarto):
    def __init__(self, numero, capacidade, diaria_base, adicional_luxo, status="livre"):
        super().__init__(numero, capacidade, diaria_base, status)
        self.adicional_luxo = adicional_luxo

    @property
    def adicional_luxo(self):
        return self._adicional_luxo

    @adicional_luxo.setter
    def adicional_luxo(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor < 0:
            raise ValueError("O acréscimo de luxo deve ser um número positivo.")
        self._adicional_luxo = float(valor)

    def calcular_diaria(self, noites):
        self.validar_noites(noites)
        return (self.diaria_base * (1 + self.adicional_luxo / 100)) * noites

    def descrever_comodidades(self):
        return "Ar-condicionado, frigobar e comodidades premium."
