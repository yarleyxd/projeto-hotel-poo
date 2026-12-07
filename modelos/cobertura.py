from modelos.suite import Suite


class Cobertura(Suite):
    def __init__(
        self, numero, capacidade, diaria_base, adicional_luxo,
        sala_estar, taxa_fixa, status="livre"
    ):
        super().__init__(numero, capacidade, diaria_base, adicional_luxo, sala_estar, status)
        self.taxa_fixa = taxa_fixa

    @property
    def taxa_fixa(self):
        return self.__taxa_fixa

    @taxa_fixa.setter
    def taxa_fixa(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor < 0:
            raise ValueError("A taxa fixa deve ser um número não negativo.")
        self.__taxa_fixa = float(valor)

    def calcular_diaria(self, noites):
        self.validar_noites(noites)
        return super().calcular_diaria(noites) + self.taxa_fixa

    def descrever_comodidades(self):
        return super().descrever_comodidades() + " Possui área exclusiva de cobertura."
