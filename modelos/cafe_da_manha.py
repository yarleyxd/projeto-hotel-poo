from modelos.servico_extra import ServicoExtra


class CafeDaManha(ServicoExtra):
    codigo = "cafe_da_manha"

    def descricao(self):
        return "Cafe da manha incluso."

    def calcular_custo(self):
        return 30