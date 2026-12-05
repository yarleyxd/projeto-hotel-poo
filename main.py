from erros import (
    CapacidadeExcedidaError,
    HotelError,
    NumeroQuartoInvalidoError,
    PeriodoInvalidoError,
    QuartoNaoEncontradoError,
)
from modelos.cafe_da_manha import CafeDaManha
from modelos.cobertura import Cobertura
from modelos.familia import Familia
from modelos.lavanderia import Lavanderia
from modelos.quarto import Quarto
from modelos.servico_extra import ServicoExtra
from modelos.spa import Spa
from modelos.standard import Standard

# =====================================================================
# TESTES ORIGINAIS DO PROJETO (ABSTRAÇÃO, HERANÇA, POLIMORFISMO, ETC.)
# =====================================================================

# Teste da classe Quarto (abstrata)
try:
    quarto = Quarto(101, 2, 150)
except TypeError as erro:
    print("Erro esperado ao instanciar Quarto:")
    print(erro)

# Teste da classe Standard
standard = Standard(102, 2, 180, "casal")

print("--- Quarto Standard ---")
print("Número:", standard.numero)
print("Capacidade:", standard.capacidade)
print("Diária:", standard.diaria_base)

print("Valor de 3 noites:", standard.calcular_diaria(3))
print(standard.descrever_comodidades())

# Teste das classes folha
quartos = [
    standard,
    Familia(103, 4, 250, 30),
    Cobertura(104, 5, 600, 150, True, 200),
]

print("--- Testando quartos ---")
for quarto in quartos:
    print(quarto)
    print("Valor de 3 noites:", quarto.calcular_diaria(3))
    print(quarto.descrever_comodidades())
    print("Descrição:", quarto.descrever_quarto())

# Teste de isinstance()
print("--- Teste de herança ---")
for quarto in quartos:
    print(f"{quarto} é instância de Quarto:", isinstance(quarto, Quarto))

# Teste de serviços extras
print("\n--- Teste dos serviços extras ---")

servicos = [
    CafeDaManha(),
    Spa(),
    Lavanderia(),
]

for servico in servicos:
    if isinstance(servico, ServicoExtra):
        print(servico.descricao())
        print("Custo: R$", servico.calcular_custo())

print("\n--- Teste da constante e contador ---")
print("Taxa de serviço:", Quarto.TAXA_SERVICO)
print("Total de quartos criados:", Quarto.obter_total_quartos())

print("\n--- Teste do staticmethod ---")
print("Número 101 válido?", Quarto.validar_numero(101))
print("Número -5 válido?", Quarto.validar_numero(-5))


# =====================================================================
# PARTE DE CARLOS ÍTALO — TRATAMENTO DE EXCEÇÕES E MENU INTERATIVO
# =====================================================================


def ler_inteiro(mensagem, minimo=None):
    """Lê um número inteiro do usuário repetindo até receber um valor válido."""
    while True:
        entrada = input(mensagem).strip()
        try:
            valor = int(entrada)
            if minimo is not None and valor < minimo:
                raise ValueError(f"O valor deve ser maior ou igual a {minimo}.")
        except ValueError as erro:
            print(f"[Entrada inválida] {erro} Tente novamente.")
        else:
            return valor


def buscar_quarto(lista_quartos, numero):
    """Localiza um quarto pelo número ou lança exceção própria."""
    if not Quarto.validar_numero(numero):
        raise NumeroQuartoInvalidoError(numero)

    for item in lista_quartos:
        if item.numero == numero:
            return item

    raise QuartoNaoEncontradoError(numero)


def simular_estadia(lista_quartos):
    """Simula o cálculo de estadia validando entrada, capacidade e período."""
    numero_quarto = ler_inteiro("Digite o número do quarto: ", minimo=1)
    hospedes = ler_inteiro("Digite a quantidade de hóspedes: ", minimo=1)
    noites = ler_inteiro("Digite a quantidade de noites: ")

    operacao_concluida = False

    try:
        quarto_selecionado = buscar_quarto(lista_quartos, numero_quarto)

        if not isinstance(noites, int) or isinstance(noites, bool) or noites <= 0:
            raise PeriodoInvalidoError(noites)

        if hospedes > quarto_selecionado.capacidade:
            raise CapacidadeExcedidaError(quarto_selecionado.capacidade, hospedes)

        valor_estadia = quarto_selecionado.calcular_diaria(noites)
    except CapacidadeExcedidaError as erro:
        print(f"[Erro de capacidade] {erro}")
    except PeriodoInvalidoError as erro:
        print(f"[Erro de período] {erro}")
    except HotelError as erro:
        print(f"[Erro no hotel] {erro}")
    else:
        operacao_concluida = True
        print("\n--- Simulação de Estadia Confirmada ---")
        print(f"Quarto: {quarto_selecionado}")
        print(f"Hóspedes: {hospedes}/{quarto_selecionado.capacidade}")
        print(f"Noites: {noites}")
        print(f"Valor total estimado: R$ {valor_estadia:.2f}")
    finally:
        status = "sucesso" if operacao_concluida else "interrompida com erro"
        print(f"[Log da operação] Simulação de estadia finalizada ({status}).")


def simular_servico_extra(lista_servicos):
    """Permite escolher um serviço extra com tratamento de erro de índice/entrada."""
    print("\n--- Serviços Extras Disponíveis ---")
    for indice, servico in enumerate(lista_servicos, start=1):
        print(f"{indice}. {servico.descricao()} - R$ {servico.calcular_custo():.2f}")

    escolha = ler_inteiro("Escolha o número do serviço extra: ")
    selecionado = None

    try:
        if escolha < 1 or escolha > len(lista_servicos):
            raise IndexError("Opção de serviço extra fora do intervalo disponível.")
        selecionado = lista_servicos[escolha - 1]
    except IndexError as erro:
        print(f"[Erro de seleção] {erro}")
    else:
        print(f"Serviço selecionado: {selecionado.descricao()} | Valor: R$ {selecionado.calcular_custo():.2f}")
    finally:
        if selecionado is not None:
            print("[Resumo] Consulta de serviço extra concluída.")
        else:
            print("[Resumo] Nenhuma cobrança de serviço extra foi aplicada.")


def listar_quartos(lista_quartos):
    """Lista os quartos cadastrados usando polimorfismo."""
    print("\n--- Quartos Cadastrados ---")
    for item in lista_quartos:
        print(f"- {item} | {item.descrever_quarto()}")


def executar_menu(lista_quartos, lista_servicos):
    """Executa o menu principal mantendo-o ativo mesmo após erros."""
    while True:
        print("\n=== MENU DO HOTEL ===")
        print("1. Listar quartos")
        print("2. Simular estadia (validar capacidade e noites)")
        print("3. Consultar serviço extra")
        print("4. Testar exceção base HotelError (quarto inválido/inexistente)")
        print("0. Sair")

        try:
            opcao = ler_inteiro("Escolha uma opção: ")

            if opcao == 1:
                listar_quartos(lista_quartos)
            elif opcao == 2:
                simular_estadia(lista_quartos)
            elif opcao == 3:
                simular_servico_extra(lista_servicos)
            elif opcao == 4:
                numero_teste = ler_inteiro("Informe um número de quarto para testar (ex.: 999 ou -1): ")
                buscar_quarto(lista_quartos, numero_teste)
            elif opcao == 0:
                print("Encerrando o sistema do hotel. Até logo!")
                break
            else:
                print("[Aviso] Opção de menu inexistente. Escolha entre 0 e 4.")
        except HotelError as erro:
            print(f"[Exceção capturada via HotelError] {erro}")
        except Exception as erro:
            print(f"[Erro inesperado] {erro}")
        finally:
            print("-" * 45)


if __name__ == "__main__":
    executar_menu(quartos, servicos)