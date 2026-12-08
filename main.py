from datetime import date, datetime

from erros import (
    HotelError,
    CapacidadeExcedidaError,
    QuartoOcupadoError,
    DatasInvalidasError,
    ReservaNaoEncontradaError,
)
from modelos.cobertura import Cobertura
from modelos.familia import Familia
from modelos.hotel import Hotel
from modelos.hospede import Hospede
from modelos.luxo import Luxo
from modelos.standard import Standard
from modelos.suite import Suite


def ler_inteiro(mensagem, minimo=None):
    while True:
        try:
            valor = int(input(mensagem).strip())
            if minimo is not None and valor < minimo:
                print(f"Informe um número maior ou igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def ler_data(mensagem):
    formatos = ("%d-%m-%Y", "%d/%m/%Y", "%d-%m-%y", "%d/%m/%y")

    while True:
        texto = input(mensagem).strip()
        
        for formato in formatos:
            try:
                return datetime.strptime(texto, formato).date()
            except ValueError:
                continue
            
            print("Data inválida. Use o formato DD-MM-AAAA ou DD/MM/AAAA")


def cadastrar_quarto(hotel):
    print("\nTipos: 1-Standard | 2-Família | 3-Luxo | 4-Suíte | 5-Cobertura")
    tipo = ler_inteiro("Tipo do quarto: ", 1)
    numero = ler_inteiro("Número: ", 1)
    capacidade = ler_inteiro("Capacidade: ", 1)
    diaria = float(input("Diária base (R$): ").replace(",", "."))
    if tipo == 1:
        quarto = Standard(numero, capacidade, diaria, input("Tipo de cama: "))
    elif tipo == 2:
        adicional = float(input("Adicional por pessoa/noite (R$): ").replace(",", "."))
        quarto = Familia(numero, capacidade, diaria, adicional)
    elif tipo == 3:
        percentual = float(input("Acréscimo percentual de luxo: ").replace(",", "."))
        quarto = Luxo(numero, capacidade, diaria, percentual)
    elif tipo == 4:
        percentual = float(input("Acréscimo percentual de luxo: ").replace(",", "."))
        sala = input("Possui sala de estar? (s/n): ").strip().lower() == "s"
        quarto = Suite(numero, capacidade, diaria, percentual, sala)
    elif tipo == 5:
        percentual = float(input("Acréscimo percentual de luxo: ").replace(",", "."))
        sala = input("Possui sala de estar? (s/n): ").strip().lower() == "s"
        taxa = float(input("Taxa fixa da cobertura (R$): ").replace(",", "."))
        quarto = Cobertura(numero, capacidade, diaria, percentual, sala, taxa)
    else:
        print("Tipo de quarto inexistente.")
        return
    hotel.cadastrar_quarto(quarto)
    print(f"Quarto {numero} cadastrado com sucesso.")


def cadastrar_hospede(hotel):
    nome = input("Nome: ").strip()
    documento = input("Documento (CPF ou identificação): ").strip()
    telefone = input("Telefone: ").strip()
    hotel.cadastrar_hospede(Hospede(nome, documento, telefone))
    print("Hóspede cadastrado com sucesso.")


def listar_quartos_livres(hotel):
    quartos = hotel.listar_quartos_livres()
    if not quartos:
        print("Não há quartos livres cadastrados.")
        return
    print("\n--- QUARTOS LIVRES ---")
    for quarto in quartos:
        print(f"{quarto.descrever_quarto()} | {quarto.descrever_comodidades()}")


def reservar_quarto(hotel):
    documento = input("Documento do hóspede: ").strip()
    numero = ler_inteiro("Número do quarto: ", 1)
    entrada = ler_data("Data de entrada (DD-MM-AAAA ou DD/MM/AAAA): ")
    saida = ler_data("Data de saída (DD-MM-AAAA ou DD/MM/AAAA): ")
    quantidade = ler_inteiro("Quantidade de hóspedes: ", 1)
    reserva = hotel.reservar(documento, numero, entrada, saida, quantidade)
    print(f"Reserva realizada: {reserva}")
    print(f"Estimativa das diárias: R$ {reserva.calcular_subtotal():.2f}")


def adicionar_servico(hotel):
    identificador = ler_inteiro("Número da reserva ativa: ", 1)
    print("Serviços: cafe_da_manha, spa, lavanderia")
    codigo = input("Código do serviço: ").strip().lower()
    reserva = hotel.adicionar_servico_extra(identificador, codigo)
    servico = hotel.catalogo_servicos[codigo]
    print(f"{servico.descricao()} Serviço adicionado à reserva {reserva.identificador}.")


def checkout(hotel):
    identificador = ler_inteiro("Número da reserva: ", 1)
    conta = hotel.fazer_checkout(identificador)
    print("\n========== CONTA FINAL ==========")
    print(conta["reserva"])
    print(f"Diárias:       R$ {conta['diarias']:.2f}")
    print(f"Serviços:      R$ {conta['servicos']:.2f}")
    print(f"Subtotal:      R$ {conta['subtotal']:.2f}")
    print(f"Taxa serviço:  R$ {conta['taxa_servico']:.2f}")
    print(f"TOTAL:         R$ {conta['total']:.2f}")
    print("Checkout concluído. Quarto liberado.")


def cancelar_reserva(hotel):
    identificador = ler_inteiro("Número da reserva: ", 1)
    reserva = hotel.cancelar_reserva(identificador)
    print(f"Reserva {reserva.identificador} cancelada. Quarto liberado.")


def relatorio_ocupacao(hotel):
    relatorio = hotel.relatorio_ocupacao()
    print("\n======= RELATÓRIO DE OCUPAÇÃO =======")
    print(f"Total de quartos: {relatorio['total']}")
    print(f"Ocupados:         {relatorio['ocupados']}")
    print(f"Livres:           {relatorio['livres']}")
    print(f"Em manutenção:    {relatorio['manutencao']}")
    print(f"Taxa de ocupação: {relatorio['taxa_ocupacao']:.1f}%")


def executar_menu():
    hotel = Hotel()
    while True:
        print("\n========== SISTEMA DE HOTEL ==========")
        print("1. Cadastrar quarto")
        print("2. Cadastrar hóspede")
        print("3. Listar quartos livres")
        print("4. Realizar reserva")
        print("5. Adicionar serviço extra")
        print("6. Fazer check-out e emitir conta")
        print("7. Cancelar reserva")
        print("8. Relatório de ocupação")
        print("0. Sair")
        opcao = ler_inteiro("Escolha uma opção: ")

        try:
            if opcao == 1:
                cadastrar_quarto(hotel)
            elif opcao == 2:
                cadastrar_hospede(hotel)
            elif opcao == 3:
                listar_quartos_livres(hotel)
            elif opcao == 4:
                reservar_quarto(hotel)
            elif opcao == 5:
                adicionar_servico(hotel)
            elif opcao == 6:
                checkout(hotel)
            elif opcao == 7:
                cancelar_reserva(hotel)
            elif opcao == 8:
                relatorio_ocupacao(hotel)
            elif opcao == 0:
                hotel.salvar_dados()
                print("Dados salvos. Sistema encerrado.")
                break
            else:
                print("Opção inexistente. Escolha de 0 a 8.")
        except QuartoOcupadoError as erro:
            print(f"[Quarto indisponível] {erro}")
        except CapacidadeExcedidaError as erro:
            print(f"[Capacidade excedida] {erro}")
        except DatasInvalidasError as erro:
            print(f"[Datas inválidas] {erro}")
        except ReservaNaoEncontradaError as erro:
            print(f"[Reserva não encontrada] {erro}")
        except HotelError as erro:
            print(f"[Erro do hotel] {erro}")
        except (ValueError, TypeError) as erro:
            print(f"[Dados inválidos] {erro}")
        finally:
            print("--------------------------------------")


if __name__ == "__main__":
    executar_menu()
