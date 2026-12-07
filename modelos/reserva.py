from datetime import date, datetime

from erros import DatasInvalidasError, PeriodoInvalidoError


class Reserva:
    """Registro de uma reserva, seus hóspedes, quarto e serviços contratados."""
    def __init__(
        self, identificador, hospede, quarto, entrada, saida,
        quantidade_hospedes, servicos=None, status="ativa"
    ):
        self.identificador = int(identificador)
        self.hospede = hospede
        self.quarto = quarto
        self.entrada = self._normalizar_data(entrada)
        self.saida = self._normalizar_data(saida)
        self.quantidade_hospedes = quantidade_hospedes
        self.servicos = list(servicos or [])
        self.status = status
        self.noites = self.calcular_noites(self.entrada, self.saida)

    @staticmethod
    def _normalizar_data(valor):
        if isinstance(valor, datetime):
            return valor.date()
        if isinstance(valor, date):
            return valor
        if isinstance(valor, str):
            try:
                return date.fromisoformat(valor)
            except ValueError:
                pass
        raise DatasInvalidasError(valor, valor)

    @staticmethod
    def calcular_noites(entrada, saida):
        try:
            inicio = Reserva._normalizar_data(entrada)
            fim = Reserva._normalizar_data(saida)
        except DatasInvalidasError:
            raise
        noites = (fim - inicio).days
        if noites <= 0:
            raise DatasInvalidasError(entrada, saida)
        return noites

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, valor):
        if valor not in {"ativa", "finalizada", "cancelada"}:
            raise ValueError("Status de reserva inválido.")
        self._status = valor

    @property
    def quantidade_hospedes(self):
        return self._quantidade_hospedes

    @quantidade_hospedes.setter
    def quantidade_hospedes(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("A quantidade de hóspedes deve ser um inteiro positivo.")
        self.quarto.validar_ocupacao(valor)
        self._quantidade_hospedes = valor

    def adicionar_servico(self, servico):
        self.servicos.append(servico)

    def calcular_valor_diarias(self):
        from modelos.familia import Familia
        if isinstance(self.quarto, Familia):
            return self.quarto.calcular_diaria(
                self.noites, self.quantidade_hospedes
            )
        return self.quarto.calcular_diaria(self.noites)

    def calcular_subtotal(self):
        valor_quarto = self.calcular_valor_diarias()
        valor_servicos = sum(servico.calcular_custo() for servico in self.servicos)
        return valor_quarto + valor_servicos

    def para_linha(self):
        codigos = ",".join(servico.codigo for servico in self.servicos)
        return "|".join((
            str(self.identificador),
            self.hospede.documento,
            str(self.quarto.numero),
            self.entrada.isoformat(),
            self.saida.isoformat(),
            str(self.quantidade_hospedes),
            codigos,
            self.status,
        ))

    @classmethod
    def de_linha(cls, linha, hospedes, quartos, catalogo_servicos):
        partes = linha.rstrip("\n").split("|")
        if len(partes) != 8:
            raise ValueError("Registro de reserva malformado.")
        identificador, documento, numero_quarto, entrada, saida, quantidade, codigos, status = partes
        hospede = hospedes[documento]
        quarto = quartos[int(numero_quarto)]
        servicos = [
            catalogo_servicos[codigo]
            for codigo in codigos.split(",") if codigo
        ]
        return cls(
            int(identificador), hospede, quarto, entrada, saida,
            int(quantidade), servicos, status
        )

    def __str__(self):
        return (
            f"Reserva #{self.identificador} | {self.hospede.nome} | "
            f"Quarto {self.quarto.numero} | {self.noites} noite(s) | {self.status}"
        )
