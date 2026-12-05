# Sistema de Gerenciamento de Hotel

Projeto desenvolvido para a disciplina de Programação Orientada a Objetos (POO).

## Integrantes

- Carlos Ítalo Alves Ferreira
- Yarley Aguiar de Sousa
- Vinícius Maia Silva

## Objetivo

Desenvolver um sistema para modelagem de quartos de hotel utilizando conceitos fundamentais de Programação Orientada a Objetos.

## Estrutura de Classes

O sistema possui uma hierarquia de classes baseada na classe principal `Quarto`.

### Hierarquia

```text
Quarto
├── Standard
├── Familia
└── Luxo
    └── Suite
        └── Cobertura
```

## Conceitos de POO Aplicados

### Herança

As classes Standard, Familia e Luxo herdam da classe Quarto. As classes Suite e Cobertura herdam de classes especializadas, formando uma hierarquia multinível.

### Polimorfismo

Os métodos `calcular_diaria()` e `descrever_comodidades()` são redefinidos nas subclasses para comportamentos específicos.

### Encapsulamento

Os atributos de cada classe são armazenados internamente e manipulados pelos métodos dos objetos.

## Arquivos

- quarto.py
- standard.py
- familia.py
- luxo.py
- suite.py
- cobertura.py

## Diagrama UML

Consulte o arquivo `diagrama.md`.

## Tecnologias

- Python 3
- Git
- GitHub
- Visual Studio Code

### Classe Abstrata

A classe abstrata `Quarto` possui os métodos abstratos `calcular_diaria()` e `descrever_comodidades()`.

As classes `Standard`, `Familia` e `Luxo` implementam esses métodos. `Suite` e `Cobertura` herdam os métodos implementados.

### Interface

A interface `ServicoExtra` possui os métodos `descricao()` e `calcular_custo()`.

As classes `CafeDaManha`, `Spa` e `Lavanderia` implementam essa interface.

### Testes

O `main.py` demonstra o erro ao tentar instanciar a classe abstrata `Quarto`, utiliza os métodos polimórficos nas classes de quartos e utiliza `isinstance()` para verificar os serviços extras.


# Parte 3 – Encapsulamento

## Visibilidade dos atributos

Foi aplicado o encapsulamento para controlar o acesso aos atributos das classes.

| Classe | Atributo | Visibilidade | Justificativa |
|---|---|---|---|
| Quarto | `_numero` | Protegida | O acesso é controlado pela propriedade `numero`. |
| Quarto | `_capacidade` | Protegida | O acesso é controlado pela propriedade `capacidade`. |
| Quarto | `_diaria_base` | Protegida | O acesso é controlado pela propriedade `diaria_base`. |
| Standard | `_tipo_cama` | Protegida | O atributo é acessado pela propriedade `tipo_cama`. |
| Familia | `_adicional_por_pessoa` | Protegida | O acesso é controlado pela propriedade correspondente. |
| Luxo | `_adicional_luxo` | Protegida | Evita o acesso direto ao atributo fora da classe e suas subclasses. |
| Suite | `_sala_estar` | Protegida | Evita o acesso direto ao atributo fora da classe e suas subclasses. |
| Cobertura | `__taxa_fixa` | Privada | Restringe o acesso direto ao atributo fora da classe. |

## Propriedades implementadas

Foram utilizadas propriedades com `@property` e `@setter` para controlar o acesso e validar os dados.

- `Quarto.numero`: propriedade com validação de número inteiro positivo.
- `Quarto.capacidade`: propriedade com validação de capacidade inteira positiva.
- `Quarto.diaria_base`: propriedade que valida se o valor é numérico e maior ou igual a zero.
- `Quarto.tipo_quarto`: propriedade somente leitura que retorna o tipo do quarto.
- `Quarto.valor_diaria`: propriedade calculada com base no valor da diária.
- `Standard.tipo_cama`: propriedade que valida se o tipo de cama foi informado.
- `Familia.adicional_por_pessoa`: propriedade que valida se o adicional é numérico e maior ou igual a zero.
- `Familia.valor_diaria`: propriedade calculada considerando a diária base e o adicional por pessoa.

## Atributos e métodos de classe

Na classe `Quarto`, foram implementados:

- `TAXA_SERVICO`: constante de classe com valor de 0.10.
- `total_quartos`: contador de objetos criados, incrementado durante a inicialização dos quartos.
- `obter_total_quartos()`: método de classe (`@classmethod`) que retorna o total de quartos criados.
- `validar_numero()`: método estático (`@staticmethod`) utilizado para validar o número do quarto.

Também foi implementado o método privado `__validar_valor()`, utilizado internamente pela propriedade `diaria_base` para validar o valor informado.

## Testes de proteção

Foram realizados quatro testes pelo terminal para verificar o funcionamento do encapsulamento.

### 1. Tentativa de atribuir um valor inválido

Foi atribuído o valor `-10` à propriedade `diaria_base`.

Resultado:

```text
ValueError: A diária base deve ser um número maior ou igual a zero.
```

### 2. Tentativa de alterar uma propriedade somente leitura

Foi tentado atribuir um novo valor à propriedade `tipo_quarto`.

Resultado:

```text
AttributeError: property 'tipo_quarto' of 'Standard' object has no setter
```

### 3. Tentativa de acessar diretamente um atributo privado

Foi tentado acessar diretamente o atributo `__taxa_fixa` da classe `Cobertura`.

Resultado:

```text
AttributeError: 'Cobertura' object has no attribute '__taxa_fixa'
```

### 4. Tentativa de chamar externamente um método privado

Foi tentado chamar diretamente o método `__validar_valor()` de um objeto `Standard`.

Resultado:

```text
AttributeError: 'Standard' object has no attribute '__validar_valor'
```

Os quatro testes apresentaram os erros esperados, demonstrando o funcionamento das validações, da propriedade somente leitura e do encapsulamento de atributos e métodos privados.

## Divisão das tarefas

| Integrante | Atividades realizadas |
|---|---|
| Yarley Aguiar de Sousa | Encapsulamento das primeiras classes, implementação de propriedades e validações, testes e primeiro commit. |
| Carlos Ítalo Alves Ferreira | Encapsulamento das classes restantes, implementação da constante, contador, `@classmethod`, `@staticmethod`. |
| Vinícius Maia Silva | Implementação do método privado, realização dos testes de proteção, atualização do README, atualização do diagrama UML e integração final do projeto. |

# Parte 4 – Tratamento de Exceções

## 1. Hierarquia de exceções

Foi criada uma hierarquia de exceções personalizadas para representar erros relacionados às regras de negócio do sistema de hotel.

A classe `HotelError` é a exceção base do projeto e herda de `Exception`. As demais exceções específicas herdam de `HotelError`.

| Exceção | Herda de | Dados que carrega | Regra de domínio |
|---|---|---|---|
| `HotelError` | `Exception` | Nenhum | Exceção base para erros do sistema do hotel. |
| `PeriodoInvalidoError` | `HotelError` | `noites` | A quantidade de noites deve ser um inteiro positivo. |
| `CapacidadeExcedidaError` | `HotelError` | `capacidade`, `solicitado` | A quantidade de hóspedes não pode exceder a capacidade do quarto. |
| `NumeroQuartoInvalidoError` | `HotelError` | `numero` | O número do quarto deve ser um inteiro positivo. |
| `QuartoNaoEncontradoError` | `HotelError` | `numero` | O número informado deve corresponder a um quarto cadastrado. |

As exceções específicas armazenam os dados relacionados ao erro em atributos e utilizam `super().__init__(mensagem)` para definir suas mensagens.

## 2. Pontos onde as exceções são levantadas (`raise`)

As exceções personalizadas são levantadas nos métodos de negócio quando alguma regra do sistema é violada.

| Classe ou função | Método | Exceção | Quando ocorre |
|---|---|---|---|
| `Standard` | `calcular_diaria()` | `PeriodoInvalidoError` | Quando a quantidade de noites não é um inteiro positivo. |
| `Familia` | `calcular_diaria()` | `PeriodoInvalidoError` | Quando a quantidade de noites não é um inteiro positivo. |
| `Luxo` | `calcular_diaria()` | `PeriodoInvalidoError` | Quando a quantidade de noites não é um inteiro positivo. |
| `main.py` | `buscar_quarto()` | `NumeroQuartoInvalidoError` | Quando o número informado não é positivo. |
| `main.py` | `buscar_quarto()` | `QuartoNaoEncontradoError` | Quando não existe quarto com o número informado. |
| `main.py` | `simular_estadia()` | `PeriodoInvalidoError` | Quando a quantidade de noites é inválida. |
| `main.py` | `simular_estadia()` | `CapacidadeExcedidaError` | Quando a quantidade de hóspedes ultrapassa a capacidade do quarto. |

Também é utilizado `IndexError` em `simular_servico_extra()` quando a opção escolhida está fora do intervalo de serviços disponíveis.

## 3. Pontos onde as exceções são tratadas (`try/except`)

| Arquivo/função | Operação | Exceções tratadas | O que faz |
|---|---|---|---|
| `main.py` — `ler_inteiro()` | Conversão da entrada para inteiro | `ValueError` | Informa que a entrada é inválida e solicita novamente. |
| `main.py` — `simular_estadia()` | Simulação da estadia | `CapacidadeExcedidaError`, `PeriodoInvalidoError` e `HotelError` | Apresenta a mensagem correspondente ao erro. |
| `main.py` — `simular_servico_extra()` | Seleção de serviço extra | `IndexError` | Informa quando a opção está fora do intervalo disponível. |
| `main.py` — `executar_menu()` | Execução das opções do menu | `HotelError` e `Exception` | Captura erros do hotel e outros erros inesperados, mantendo o menu em execução. |

A função `ler_inteiro()` utiliza um laço com `try/except` para repetir a leitura até receber um número inteiro válido.

Na função `simular_estadia()`, as exceções específicas são tratadas antes da exceção base `HotelError`.

As funções `simular_estadia()`, `simular_servico_extra()` e `executar_menu()` utilizam `else` e/ou `finally` para executar ações após o tratamento das exceções, como apresentar o resultado da operação e registrar sua finalização.

## 4. Testes de erro

Foram realizados testes pelo terminal para verificar o funcionamento das exceções personalizadas, das entradas inválidas e da continuidade do menu.

### Teste 1 – Período inválido

**Situação:** informar zero noites durante a simulação de estadia.

**Esperado:** capturar `PeriodoInvalidoError`.

**Resultado no terminal:**

```text
[Erro de período] A quantidade de noites deve ser um inteiro positivo. Valor recebido: 0.
[Log da operação] Simulação de estadia finalizada (interrompida com erro).
```

### Teste 2 – Capacidade excedida

**Situação:** informar três hóspedes para um quarto com capacidade para duas pessoas.

**Esperado:** capturar `CapacidadeExcedidaError`.

**Resultado no terminal:**

```text
[Erro de capacidade] Capacidade do quarto excedida: Limite de 2 pessoa(s), mas foram solicitadas 3.
[Log da operação] Simulação de estadia finalizada (interrompida com erro).
```

### Teste 3 – Entrada não numérica

**Situação:** digitar `abc` quando o menu solicita um número inteiro.

**Esperado:** capturar `ValueError` e solicitar novamente a entrada.

**Resultado no terminal:**

```text
[Entrada inválida] invalid literal for int() with base 10: 'abc' Tente novamente.
```

### Teste 4 – Número de quarto inválido

**Situação:** informar `-1` como número do quarto.

**Esperado:** levantar `NumeroQuartoInvalidoError` e capturá-la por meio de `HotelError`.

**Resultado no terminal:**

```text
[Exceção capturada via HotelError] Número de quarto inválido: -1. Informe um número positivo.
```

### Teste 5 – Quarto não encontrado

**Situação:** informar o número `999`, que não corresponde a nenhum quarto cadastrado.

**Esperado:** levantar `QuartoNaoEncontradoError` e capturá-la por meio de `HotelError`.

**Resultado no terminal:**

```text
[Exceção capturada via HotelError] Quarto nº 999 não encontrado no cadastro do hotel.
```

### Teste 6 – Fluxo sem erros

**Situação:** realizar uma simulação com o quarto 102, um hóspede e duas noites.

**Esperado:** executar o bloco `else` e finalizar a operação pelo `finally`.

**Resultado no terminal:**

```text
--- Simulação de Estadia Confirmada ---
Quarto: Quarto 102 (R$ 180.00) - Standard, cama casal
Hóspedes: 1/2
Noites: 2
Valor total estimado: R$ 360.00
[Log da operação] Simulação de estadia finalizada (sucesso).
```

Os testes demonstraram que as exceções são identificadas e tratadas corretamente e que o menu continua funcionando após as situações de erro.

## 5. Diagrama UML atualizado

O diagrama atualizado, incluindo a hierarquia de exceções, seus atributos e as dependências `raises`, está no arquivo `diagrama.md`.

## 6. Como executar

Execute o arquivo principal na pasta do projeto:

```bash
python main.py
```

O programa apresenta os testes das classes e, em seguida, disponibiliza o menu interativo do hotel.

## 7. Divisão das tarefas

| Integrante | Atividades realizadas |
|---|---|
| Yarley Aguiar de Sousa | Criação da exceção base `HotelError`, criação das exceções específicas com atributos adicionais e implementação dos pontos de `raise` nas regras de negócio. |
| Carlos Ítalo Alves Ferreira | Implementação dos tratamentos `try/except`, função `ler_inteiro()`, captura de exceções próprias e implementação do menu interativo. |
| Vinícius Maia Silva | Atualização do diagrama UML, documentação da Parte 4 no README e realização e registro dos testes de erro no terminal. |