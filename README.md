# Sistema de Gerenciamento de Hotel

Projeto desenvolvido para a disciplina de Programação Orientada a Objetos (POO), utilizando Python.

## Integrantes

- Carlos Ítalo Alves Ferreira
- Yarley Aguiar de Sousa
- Vinícius Maia Silva

## Objetivo

Desenvolver um sistema de reservas de hotel, com diferentes tipos de quartos, cálculo de diárias, serviços extras e conta final do hóspede.

## Estrutura de Classes

O sistema possui uma hierarquia de quartos baseada na classe abstrata `Quarto`.

### Hierarquia

```text
Quarto
├── Standard
├── Familia
└── Luxo
    └── Suite
        └── Cobertura
```

Os serviços extras não fazem parte da hierarquia de quartos. Eles seguem a interface `ServicoExtra`, implementada por `CafeDaManha`, `Spa` e `Lavanderia`.

## Conceitos de POO Aplicados

### Herança

As classes `Standard`, `Familia` e `Luxo` herdam de `Quarto`. `Suite` herda de `Luxo`, e `Cobertura` herda de `Suite`.

### Polimorfismo

Os métodos `calcular_diaria()` e `descrever_comodidades()` possuem implementações específicas nos tipos de quarto. Assim, cada tipo calcula sua diária e apresenta suas comodidades de acordo com suas características.

### Abstração

A classe abstrata `Quarto` define os métodos `calcular_diaria()` e `descrever_comodidades()`, que são implementados pelas classes concretas.

A classe abstrata `ServicoExtra` define os métodos `descricao()` e `calcular_custo()`, implementados por `CafeDaManha`, `Spa` e `Lavanderia`.

### Encapsulamento

Os atributos são controlados por propriedades (`@property` e `@setter`), que verificam os valores antes de permitir alterações.

A propriedade `Quarto.ocupado` é somente leitura. O status do quarto aceita apenas `livre`, `ocupado` ou `manutenção`.

## Parte 3 – Encapsulamento

### Propriedades implementadas

- `Quarto.numero`: valida se o número é um inteiro positivo.
- `Quarto.capacidade`: valida se a capacidade é um inteiro positivo.
- `Quarto.diaria_base`: valida se a diária é maior que zero.
- `Quarto.status`: aceita apenas os status permitidos.
- `Quarto.ocupado`: informa se o quarto está ocupado e não possui setter.
- `Hospede.nome`, `Hospede.documento` e `Hospede.telefone`: verificam se os dados foram informados.
- `Reserva.status` e `Reserva.quantidade_hospedes`: controlam os valores atribuídos.

### Atributos e métodos de classe

- `Quarto.total_quartos`: contador de quartos criados.
- `Hotel.TAXA_SERVICO`: taxa de serviço de 10% aplicada no check-out.
- `Reserva.de_linha(linha, ...)`: método de classe usado para reconstruir uma reserva a partir de uma linha do arquivo.
- `Reserva.calcular_noites(entrada, saida)`: método estático que calcula a quantidade de noites.
- `Quarto.validar_numero()`: método estático para verificar o número do quarto.

## Parte 4 – Tratamento de Exceções e Arquivos

Foi criada a classe `HotelError`, que herda de `Exception` e serve como base para as exceções específicas do sistema.

| Exceção | Situação |
|---|---|
| `PeriodoInvalidoError` | Quantidade de noites inválida. |
| `CapacidadeExcedidaError` | Quantidade de hóspedes acima da capacidade do quarto. |
| `NumeroQuartoInvalidoError` | Número de quarto inválido. |
| `QuartoNaoEncontradoError` | Quarto não cadastrado. |
| `QuartoOcupadoError` | Tentativa de reservar um quarto que não está livre. |
| `DatasInvalidasError` | Datas de entrada e saída inválidas. |
| `ReservaNaoEncontradaError` | Reserva não encontrada ou não está ativa. |

Os dados do sistema são salvos em arquivos de texto na pasta `dados/`:

- `quartos.txt`
- `hospedes.txt`
- `reservas.txt`

O sistema carrega os dados ao iniciar e atualiza os arquivos quando há alterações.

## Parte 5 – Integração

A classe `Hotel` gerencia os quartos, hóspedes, reservas e serviços extras. A classe `Reserva` guarda os dados da hospedagem, como hóspede, quarto, datas, quantidade de hóspedes, serviços contratados e situação da reserva.

### Funcionalidades do menu

1. Cadastrar quarto.
2. Cadastrar hóspede.
3. Listar quartos livres.
4. Realizar reserva.
5. Adicionar serviço extra.
6. Fazer check-out e apresentar a conta.
7. Cancelar reserva.
8. Mostrar relatório de ocupação.
0. Sair.

No check-out, o sistema calcula as diárias, os serviços extras, o subtotal, a taxa de serviço e o valor total.

## Arquivos do Projeto

- `main.py`: menu e execução do sistema.
- `erros.py`: exceções personalizadas.
- `modelos/`: classes de quartos, hóspedes, reservas, hotel e serviços extras.
- `dados/`: arquivos utilizados para salvar as informações.
- `docs/diagrama.md`: diagrama UML das classes.

## Diagrama UML

O diagrama de classes está no arquivo [`docs/diagrama.md`](docs/diagrama.md).

## Tecnologias

- Python 3
- Git
- GitHub
- Visual Studio Code

## Como executar

Com o Python instalado, abra o terminal na pasta do projeto e execute:

```bash
python main.py
```

## Divisão das tarefas

| Integrante | Atividades |
|---|---|
| Yarley Aguiar de Sousa | Criação da hierarquia de quartos e classes abstratas; encapsulamento e propriedades das classes de quarto; implementação de exceções personalizadas e validações; correções na hierarquia de validações; padronização e identificação dos serviços por código; implementação do gerenciador Hotel, integração das funcionalidades e menu principal; correções e testes. |
| Carlos Ítalo Alves Ferreira | Criação inicial do README e diagrama UML; implementação da interface ServicoExtra e dos serviços extras; implementação de constantes, contador, @classmethod, @staticmethod e método privado; tratamento de exceções e menu interativo. |
| Vinícius Maia Silva | Implementação do encapsulamento (Parte 3); atualização do README e documentação; finalização do diagrama UML; implementação de isinstance() na main; realização de testes e documentação completa. |
