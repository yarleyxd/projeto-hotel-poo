from modelos.quarto import Quarto


class Familia(Quarto):
    def __init__(self, numero, capacidade, diaria_base, adicional_por_pessoa, status="livre"):
        super().__init__(numero, capacidade, diaria_base, status)
        self.adicional_por_pessoa = adicional_por_pessoa

    @property
    def adicional_por_pessoa(self):
        return self._adicional_por_pessoa

    @adicional_por_pessoa.setter
    def adicional_por_pessoa(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor < 0:
            raise ValueError("O adicional por pessoa deve ser um número positivo.")
        self._adicional_por_pessoa = float(valor)

    @property
    def valor_diaria(self):
        return self.diaria_base + self.adicional_por_pessoa * self.capacidade

    def calcular_diaria(self, noites, pessoas=None):
        self.validar_noites(noites)
        pessoas = self.capacidade if pessoas is None else pessoas
        if not isinstance(pessoas, int) or isinstance(pessoas, bool) or not 1 <= pessoas <= self.capacidade:
            raise ValueError("A quantidade de pessoas deve respeitar a capacidade do quarto.")
        return (self.diaria_base + self.adicional_por_pessoa * pessoas) * noites

    def descrever_comodidades(self):
        return "Camas extras e espaço ampliado para acomodar famílias."
