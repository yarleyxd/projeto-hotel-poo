class HotelError(Exception):
    """Exceção base para erros relacionados as regras do hotel."""

class PeriodoInvalidoError(HotelError):
    """Indica que a quantidade de noites informada é inválida."""

    def __init__(self, noites):
        self.noites = noites
        super().__init__(f"A quantidade de noites deve ser um inteiro positivo. Valor recebido: {noites!r}.")
    
class CapacidadeExcedidaError(HotelError):
    """Indica que a quantidade solicitada de hóspedes excede a capacidade"""

    def __init__(self, capacidade, solicitado):
        self.capacidade = capacidade
        self.solicitado = solicitado
        super().__init__(
            f"Capacidade do quarto excedida: Limite de {capacidade} pessoa(s),"
            f"mas foram solicitadas {solicitado}."
        )