class Hospede:
    """Representa uma pessoa cadastrada no hotel."""
    def __init__(self, nome, documento, telefone):
        self.nome = nome
        self.documento = documento
        self.telefone = telefone

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome do hóspede é obrigatório.")
        self._nome = valor.strip()

    @property
    def documento(self):
        return self._documento

    @documento.setter
    def documento(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O documento do hóspede é obrigatório.")
        self._documento = valor.strip()

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O telefone do hóspede é obrigatório.")
        self._telefone = valor.strip()

    def para_linha(self):
        return "|".join((self.nome, self.documento, self.telefone))

    @classmethod
    def de_linha(cls, linha):
        nome, documento, telefone = linha.rstrip("\n").split("|", 2)
        return cls(nome, documento, telefone)

    def __str__(self):
        return f"{self.nome} (documento: {self.documento}, telefone: {self.telefone})"
