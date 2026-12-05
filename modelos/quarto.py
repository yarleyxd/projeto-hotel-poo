from abc import ABC, abstractmethod
from erros import CapacidadeExcedidaError, NumeroQuartoInvalidoError, PeriodoInvalidoError


class Quarto(ABC):
    TAXA_SERVICO = 0.10  # constante de classe
    total_quartos = 0    # contador de objetos

    def __init__(self, numero, capacidade, diaria_base):
        self.numero = numero
        self.capacidade = capacidade
        self.diaria_base = diaria_base

        Quarto.total_quartos += 1

    # método privado
    def __validar_valor(self, valor):
        return (
            isinstance(valor, (int, float))
            and not isinstance(valor, bool)
            and valor >= 0
        )

    def validar_ocupacao(self, solicitado):
        if not isinstance(solicitado, int) or isinstance(solicitado, bool) or solicitado <= 0:
            raise ValueError("A quantidade de hóspedes deve ser um inteiro positivo.")
        if solicitado > self.capacidade:
            raise CapacidadeExcedidaError(self.capacidade, solicitado)
        return True

    @staticmethod
    def validar_noites(noites):
        if not isinstance(noites, int) or isinstance(noites, bool) or noites <= 0:
            raise PeriodoInvalidoError(noites)
        return True

    @classmethod
    def validar_numero_quarto(cls, numero):
        if not cls.validar_numero(numero):
            raise NumeroQuartoInvalidoError(numero)
        return True

    @classmethod
    def obter_total_quartos(cls):
        return cls.total_quartos

    @staticmethod
    def validar_numero(numero):
        return (
            isinstance(numero, int)
            and not isinstance(numero, bool)
            and numero > 0
        )

    @property
    def numero(self):
        return self._numero

    @numero.setter
    def numero(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("O número do quarto deve ser um inteiro positivo.")
        self._numero = valor

    @property
    def capacidade(self):
        return self._capacidade

    @capacidade.setter
    def capacidade(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("A capacidade deve ser um inteiro positivo.")
        self._capacidade = valor

    @property
    def diaria_base(self):
        return self._diaria_base

    @diaria_base.setter
    def diaria_base(self, valor):
        if not self.__validar_valor(valor):
            raise ValueError(
                "A diária base deve ser um número maior ou igual a zero."
            )
        self._diaria_base = valor

    @property
    def tipo_quarto(self):
        return self.__class__.__name__

    @property
    def valor_diaria(self):
        return self.calcular_diaria(1)

    @abstractmethod
    def calcular_diaria(self, noites):
        pass

    @abstractmethod
    def descrever_comodidades(self):
        pass

    def descrever_quarto(self):
        return (
            f"Quarto {self.numero} |"
            f"Capacidade: {self.capacidade} pessoas |"
            f"Diária base: R$ {self.diaria_base:.2f}"
        )

    def __str__(self):
        return f"Quarto {self.numero} (R$ {self.diaria_base:.2f})"