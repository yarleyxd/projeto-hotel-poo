# Diagrama UML

O diagrama apresenta as classes principais do sistema, seus atributos mais importantes e as relações entre elas.

```mermaid
classDiagram
    class Quarto {
        <<abstract>>
        -_numero
        -_capacidade
        -_diaria_base
        -_status
        +total_quartos$
        +ocupado
        +calcular_diaria(noites)*
        +descrever_comodidades()*
        +validar_numero(numero)$
        +obter_total_quartos()$
    }

    class Standard {
        -_tipo_cama
        +calcular_diaria(noites)
        +descrever_comodidades()
    }
    class Familia {
        -_adicional_por_pessoa
        +calcular_diaria(noites, pessoas)
        +descrever_comodidades()
    }
    class Luxo {
        -_adicional_luxo
        +calcular_diaria(noites)
        +descrever_comodidades()
    }
    class Suite {
        -_sala_estar
        +calcular_diaria(noites)
        +descrever_comodidades()
    }
    class Cobertura {
        -__taxa_fixa
        +calcular_diaria(noites)
        +descrever_comodidades()
    }

    class ServicoExtra {
        <<interface>>
        +descricao()*
        +calcular_custo()*
    }
    class CafeDaManha
    class Spa
    class Lavanderia

    class Hospede {
        -_nome
        -_documento
        -_telefone
        +de_linha(linha)$
    }

    class Reserva {
        +identificador
        +entrada
        +saida
        +quantidade_hospedes
        +noites
        +status
        +calcular_noites(entrada, saida)$
        +de_linha(linha, hospedes, quartos, servicos)$
        +calcular_subtotal()
    }

    class Hotel {
        +TAXA_SERVICO$
        +quartos
        +hospedes
        +reservas
        +cadastrar_quarto()
        +cadastrar_hospede()
        +reservar()
        +adicionar_servico_extra()
        +fazer_checkout()
        +cancelar_reserva()
        +relatorio_ocupacao()
        +salvar_dados()
        +carregar_dados()
    }

    class HotelError {
        <<exception>>
    }
    class PeriodoInvalidoError
    class CapacidadeExcedidaError
    class NumeroQuartoInvalidoError
    class QuartoNaoEncontradoError
    class QuartoOcupadoError
    class DatasInvalidasError
    class ReservaNaoEncontradaError

    Quarto <|-- Standard
    Quarto <|-- Familia
    Quarto <|-- Luxo
    Luxo <|-- Suite
    Suite <|-- Cobertura

    ServicoExtra <|.. CafeDaManha
    ServicoExtra <|.. Spa
    ServicoExtra <|.. Lavanderia

    Hotel "1" o-- "*" Quarto : administra
    Hotel "1" o-- "*" Hospede : cadastra
    Hotel "1" o-- "*" Reserva : gerencia
    Reserva "*" --> "1" Hospede : pertence a
    Reserva "*" --> "1" Quarto : utiliza
    Reserva "*" o-- "*" ServicoExtra : contrata

    Exception <|-- HotelError
    HotelError <|-- PeriodoInvalidoError
    HotelError <|-- CapacidadeExcedidaError
    HotelError <|-- NumeroQuartoInvalidoError
    HotelError <|-- QuartoNaoEncontradoError
    HotelError <|-- QuartoOcupadoError
    HotelError <|-- DatasInvalidasError
    HotelError <|-- ReservaNaoEncontradaError
```

## Relações principais

- `Standard`, `Familia` e `Luxo` herdam de `Quarto`.
- `Suite` herda de `Luxo`, e `Cobertura` herda de `Suite`.
- `CafeDaManha`, `Spa` e `Lavanderia` implementam `ServicoExtra`.
- `Hotel` gerencia os quartos, hóspedes e reservas.
- Cada `Reserva` está relacionada a um hóspede e a um quarto, podendo incluir serviços extras.
- As exceções específicas herdam de `HotelError`.
