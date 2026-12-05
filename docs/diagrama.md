# Diagrama UML

```mermaid
classDiagram

class Quarto{
    <<abstract>>
    +numero
    +capacidade
    +diaria_base
    +tipo_quarto
    +valor_diaria
    +TAXA_SERVICO$
    +total_quartos$
    -__validar_valor(valor)
    +obter_total_quartos()$
    +validar_numero(numero)$
    +calcular_diaria(noites)*
    +descrever_comodidades()*
    +descrever_quarto()
    +__str__()
}

class ServicoExtra{
    <<interface>>
    +descricao()*
    +calcular_custo()*
}

class Standard{
    +tipo_cama
}

class Familia{
    +adicional_por_pessoa
    +valor_diaria
}

class Luxo{
    +_adicional_luxo
}

class Suite{
    +_sala_estar
}

class Cobertura{
    -__taxa_fixa
}

class CafeDaManha

class Spa

class Lavanderia

class Exception

class HotelError{
    <<exception>>
}

class PeriodoInvalidoError{
    <<exception>>
    +noites
}

class CapacidadeExcedidaError{
    <<exception>>
    +capacidade
    +solicitado
}

class NumeroQuartoInvalidoError{
    <<exception>>
    +numero
}

class QuartoNaoEncontradoError{
    <<exception>>
    +numero
}

class Main{
    <<module>>
    +buscar_quarto(lista_quartos, numero)
    +simular_estadia(lista_quartos)
}

Quarto <|-- Standard
Quarto <|-- Familia
Quarto <|-- Luxo
Luxo <|-- Suite
Suite <|-- Cobertura

ServicoExtra <|.. CafeDaManha
ServicoExtra <|.. Spa
ServicoExtra <|.. Lavanderia

Exception <|-- HotelError
HotelError <|-- PeriodoInvalidoError
HotelError <|-- CapacidadeExcedidaError
HotelError <|-- NumeroQuartoInvalidoError
HotelError <|-- QuartoNaoEncontradoError

Standard ..> PeriodoInvalidoError : raises
Familia ..> PeriodoInvalidoError : raises
Luxo ..> PeriodoInvalidoError : raises

Main ..> PeriodoInvalidoError : raises
Main ..> CapacidadeExcedidaError : raises
Main ..> NumeroQuartoInvalidoError : raises
Main ..> QuartoNaoEncontradoError : raises