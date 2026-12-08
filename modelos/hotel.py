from pathlib import Path

from erros import (
    CapacidadeExcedidaError,
    QuartoNaoEncontradoError,
    QuartoOcupadoError,
    ReservaNaoEncontradaError,
    DatasInvalidasError
)
from modelos.cafe_da_manha import CafeDaManha
from modelos.cobertura import Cobertura
from modelos.familia import Familia
from modelos.hospede import Hospede
from modelos.lavanderia import Lavanderia
from modelos.luxo import Luxo
from modelos.quarto import Quarto
from modelos.reserva import Reserva
from modelos.spa import Spa
from modelos.standard import Standard
from modelos.suite import Suite


class Hotel:
    """Classe gerenciadora das coleções e regras centrais do hotel."""

    TAXA_SERVICO = 0.10

    def __init__(self, diretorio_dados=None):
        base = Path(__file__).resolve().parent.parent
        self.diretorio_dados = Path(diretorio_dados) if diretorio_dados else base / "dados"
        self.diretorio_dados.mkdir(parents=True, exist_ok=True)
        self.arquivo_quartos = self.diretorio_dados / "quartos.txt"
        self.arquivo_hospedes = self.diretorio_dados / "hospedes.txt"
        self.arquivo_reservas = self.diretorio_dados / "reservas.txt"

        self.quartos = []
        self.hospedes = []
        self.reservas = []
        self.catalogo_servicos = {
            "cafe_da_manha": CafeDaManha(),
            "spa": Spa(),
            "lavanderia": Lavanderia(),
        }
        self.carregar_dados()

    def carregar_dados(self):
        """Carrega as três entidades; arquivos ausentes são criados na primeira execução."""
        for caminho in (self.arquivo_quartos, self.arquivo_hospedes, self.arquivo_reservas):
            try:
                with open(caminho, "r", encoding="utf-8"):
                    pass
            except FileNotFoundError:
                caminho.touch()

        self.quartos.clear()
        self.hospedes.clear()
        self.reservas.clear()

        with open(self.arquivo_quartos, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                if linha.strip():
                    quarto = self._quarto_de_linha(linha)
                    self.quartos.append(quarto)

        with open(self.arquivo_hospedes, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                if linha.strip():
                    hospede = Hospede.de_linha(linha)
                    self.hospedes.append(hospede)

        mapa_hospedes = {h.documento: h for h in self.hospedes}
        mapa_quartos = {q.numero: q for q in self.quartos}
        with open(self.arquivo_reservas, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                if linha.strip():
                    reserva = Reserva.de_linha(
                        linha, mapa_hospedes, mapa_quartos, self.catalogo_servicos
                    )
                    self.reservas.append(reserva)
                    if reserva.status == "ativa":
                        reserva.quarto.status = "ocupado"

    def salvar_dados(self):
        with open(self.arquivo_quartos, "w", encoding="utf-8") as arquivo:
            for quarto in self.quartos:
                arquivo.write(self._quarto_para_linha(quarto) + "\n")

        with open(self.arquivo_hospedes, "w", encoding="utf-8") as arquivo:
            for hospede in self.hospedes:
                arquivo.write(hospede.para_linha() + "\n")

        with open(self.arquivo_reservas, "w", encoding="utf-8") as arquivo:
            for reserva in self.reservas:
                arquivo.write(reserva.para_linha() + "\n")

    @staticmethod
    def _quarto_para_linha(quarto):
        campos = [
            quarto.tipo_quarto, str(quarto.numero), str(quarto.capacidade),
            str(quarto.diaria_base), quarto.status
        ]
        if isinstance(quarto, Standard):
            campos.append(quarto.tipo_cama)
        elif isinstance(quarto, Cobertura):
            campos.extend((str(quarto.adicional_luxo), str(quarto.sala_estar), str(quarto.taxa_fixa)))
        elif isinstance(quarto, Suite):
            campos.extend((str(quarto.adicional_luxo), str(quarto.sala_estar)))
        elif isinstance(quarto, Familia):
            campos.append(str(quarto.adicional_por_pessoa))
        elif isinstance(quarto, Luxo):
            campos.append(str(quarto.adicional_luxo))
        return "|".join(campos)

    @staticmethod
    def _quarto_de_linha(linha):
        partes = linha.rstrip("\n").split("|")
        tipo, numero, capacidade, diaria, status = partes[:5]
        numero, capacidade, diaria = int(numero), int(capacidade), float(diaria)
        if tipo == "Standard":
            return Standard(numero, capacidade, diaria, partes[5], status)
        if tipo == "Familia":
            return Familia(numero, capacidade, diaria, float(partes[5]), status)
        if tipo == "Luxo":
            return Luxo(numero, capacidade, diaria, float(partes[5]), status)
        if tipo == "Suite":
            return Suite(numero, capacidade, diaria, float(partes[5]), partes[6] == "True", status)
        if tipo == "Cobertura":
            return Cobertura(
                numero, capacidade, diaria, float(partes[5]),
                partes[6] == "True", float(partes[7]), status
            )
        raise ValueError(f"Tipo de quarto desconhecido no arquivo: {tipo}")

    def cadastrar_quarto(self, quarto):
        if not isinstance(quarto, Quarto):
            raise TypeError("O objeto informado precisa ser um quarto.")
        if any(item.numero == quarto.numero for item in self.quartos):
            raise ValueError(f"Já existe um quarto com o número {quarto.numero}.")
        self.quartos.append(quarto)
        self.salvar_dados()
        return quarto

    def cadastrar_hospede(self, hospede):
        if not isinstance(hospede, Hospede):
            raise TypeError("O objeto informado precisa ser um hóspede.")
        if any(item.documento == hospede.documento for item in self.hospedes):
            raise ValueError("Já existe um hóspede com esse documento.")
        self.hospedes.append(hospede)
        self.salvar_dados()
        return hospede

    def buscar_quarto(self, numero):
        if not Quarto.validar_numero(numero):
            from erros import NumeroQuartoInvalidoError
            raise NumeroQuartoInvalidoError(numero)
        for quarto in self.quartos:
            if quarto.numero == numero:
                return quarto
        raise QuartoNaoEncontradoError(numero)

    def buscar_hospede(self, documento):
        for hospede in self.hospedes:
            if hospede.documento == documento:
                return hospede
        raise ValueError(f"Hóspede com documento {documento!r} não cadastrado.")

    def listar_quartos_livres(self):
        return [quarto for quarto in self.quartos if quarto.status == "livre"]

    def reservar(self, documento_hospede, numero_quarto, entrada, saida, quantidade_hospedes):
        if saida <= entrada:
            raise DatasInvalidasError(entrada, saida)

        hospede = self.buscar_hospede(documento_hospede)
        quarto = self.buscar_quarto(numero_quarto)
        if quarto.status != "livre":
            raise QuartoOcupadoError(quarto.numero)
        quarto.validar_ocupacao(quantidade_hospedes)

        proximo_id = max((r.identificador for r in self.reservas), default=0) + 1
        reserva = Reserva(
            proximo_id, hospede, quarto, entrada, saida, quantidade_hospedes
        )
        quarto.status = "ocupado"
        self.reservas.append(reserva)
        self.salvar_dados()
        return reserva

    def adicionar_servico_extra(self, identificador, codigo_servico):
        reserva = self.buscar_reserva_ativa(identificador)
        if codigo_servico not in self.catalogo_servicos:
            raise ValueError("Serviço extra inexistente.")
        reserva.adicionar_servico(self.catalogo_servicos[codigo_servico])
        self.salvar_dados()
        return reserva

    def buscar_reserva_ativa(self, identificador):
        for reserva in self.reservas:
            if reserva.identificador == int(identificador) and reserva.status == "ativa":
                return reserva
        raise ReservaNaoEncontradaError(identificador)

    def fazer_checkout(self, identificador):
        reserva = self.buscar_reserva_ativa(identificador)
        subtotal = reserva.calcular_subtotal()
        taxa = subtotal * self.TAXA_SERVICO
        total = subtotal + taxa
        reserva.status = "finalizada"
        reserva.quarto.status = "livre"
        self.salvar_dados()
        return {
            "reserva": reserva,
            "diarias": reserva.calcular_valor_diarias(),
            "servicos": sum(s.calcular_custo() for s in reserva.servicos),
            "subtotal": subtotal,
            "taxa_servico": taxa,
            "total": total,
        }

    def cancelar_reserva(self, identificador):
        reserva = self.buscar_reserva_ativa(identificador)
        reserva.status = "cancelada"
        reserva.quarto.status = "livre"
        self.salvar_dados()
        return reserva

    def relatorio_ocupacao(self):
        total = len(self.quartos)
        ocupados = sum(q.status == "ocupado" for q in self.quartos)
        livres = sum(q.status == "livre" for q in self.quartos)
        manutencao = sum(q.status == "manutenção" for q in self.quartos)
        return {
            "total": total,
            "ocupados": ocupados,
            "livres": livres,
            "manutencao": manutencao,
            "taxa_ocupacao": (ocupados / total * 100) if total else 0.0,
        }
