from modelos.luxo import Luxo

class Suite(Luxo):
    def __init__(self, numero, capacidade, diaria_base, adicional_luxo, sala_estar, status="livre"):
        super().__init__(numero, capacidade, diaria_base, adicional_luxo, status)
        self.sala_estar = sala_estar

    @property
    def sala_estar(self):
        return self._sala_estar

    @sala_estar.setter
    def sala_estar(self, valor):
        if not isinstance(valor, bool):
            raise ValueError("sala_estar deve ser verdadeiro ou falso.")
        self._sala_estar = valor

    def calcular_diaria(self, noites):
        return super().calcular_diaria(noites)

    def descrever_comodidades(self):
        complemento = "Possui sala de estar." if self.sala_estar else "Não possui sala de estar."
        return super().descrever_comodidades() + " " + complemento
