class HotelError(Exception):
    """Exceção base para erros relacionados às regras do hotel."""


class PeriodoInvalidoError(HotelError):
    """Indica que a quantidade de noites informada é inválida."""

    def __init__(self, noites):
        self.noites = noites
        super().__init__(
            f"A quantidade de noites deve ser um inteiro positivo. Valor recebido: {noites!r}."
        )


class CapacidadeExcedidaError(HotelError):
    """Indica que a quantidade solicitada excede a capacidade."""

    def __init__(self, capacidade, solicitado):
        self.capacidade = capacidade
        self.solicitado = solicitado
        super().__init__(
            f"Capacidade do quarto excedida: Limite de {capacidade} pessoa(s), "
            f"mas foram solicitadas {solicitado}."
        )


class NumeroQuartoInvalidoError(HotelError):
    """Indica que o número de quarto informado não é válido."""

    def __init__(self, numero):
        self.numero = numero
        super().__init__(
            f"Número de quarto inválido: {numero!r}. Informe um número positivo."
        )


class QuartoNaoEncontradoError(HotelError):
    """Indica que nenhum quarto cadastrado possui o número informado."""

    def __init__(self, numero):
        self.numero = numero
        super().__init__(f"Quarto nº {numero} não encontrado no cadastro do hotel.")