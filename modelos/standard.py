from modelos.quarto import Quarto

class Standard(Quarto):
    def __init__(self, numero, capacidade, diaria_base, tipo_cama, status="livre"):
        super().__init__(numero, capacidade, diaria_base, status)
        self.tipo_cama = tipo_cama

    @property
    def tipo_cama(self):
        return self._tipo_cama

    @tipo_cama.setter
    def tipo_cama(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O tipo de cama deve ser informado.")
        self._tipo_cama = valor.strip()

    def calcular_diaria(self, noites):
        self.validar_noites(noites)
        return self.diaria_base * noites

    def descrever_comodidades(self):
        return "Cama confortável, banheiro privativo e televisão."

    def descrever_quarto(self):
        return super().descrever_quarto() + f" | Cama: {self.tipo_cama}"

    def __str__(self):
        return super().__str__() + f" - cama {self.tipo_cama}"
