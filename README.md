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
| Carlos Ítalo Alves Ferreira| Encapsulamento das classes restantes, implementação da constante, contador, `@classmethod`, `@staticmethod`. |
| Vinícius Maia Silva | implementação do metodo privado, realização dos testes de proteção, atualização do README,atualização do diagrama UML e integração final do projeto. |