from typing import Generic, TypeVar

T = TypeVar("T")


class Pilha(Generic[T]):
    """Implementação simples de uma pilha usando lista."""

    def __init__(self) -> None:
        self._itens: list[T] = []

    def empilhar(self, item: T) -> None:
        self._itens.append(item)

    def desempilhar(self) -> T:
        if self.esta_vazia():
            raise IndexError("A pilha está vazia.")
        return self._itens.pop()

    def esta_vazia(self) -> bool:
        return len(self._itens) == 0


ABERTURAS = {
    "(": ")",
    "[": "]",
    "{": "}"
}

FECHAMENTOS = {
    ")": "(",
    "]": "[",
    "}": "{"
}


def validar_parenteses(expressao: str) -> bool:
    """
    Verifica se os delimitadores estão corretamente balanceados.

    Ignora todos os caracteres que não sejam:
    (), [], {}.
    """

    pilha = Pilha[str]()

    for caractere in expressao:

        # Encontrou um delimitador de abertura
        if caractere in ABERTURAS:
            pilha.empilhar(caractere)

        # Encontrou um delimitador de fechamento
        elif caractere in FECHAMENTOS:

            # Não existe abertura correspondente
            if pilha.esta_vazia():
                return False

            abertura = pilha.desempilhar()

            # A abertura não corresponde ao fechamento
            if abertura != FECHAMENTOS[caractere]:
                return False

    # Se a pilha estiver vazia, todos foram fechados
    return pilha.esta_vazia()


def demonstrar() -> None:
    exemplos = [
        "(a + b) * [c - d]",
        "{[( )]}",
        "if (x > 0) { return [x]; }",
        "([)]",
        "(((",
        "texto sem delimitadores",
        "}{",
        "{[()]}",
        "{[(])}",
        "((a + b) * c)"
    ]

    print("VALIDADOR DE PARÊNTESES\n")

    for expressao in exemplos:
        resultado = (
            "balanceada"
            if validar_parenteses(expressao)
            else "inválida"
        )

        print(f"{resultado:12} | {expressao}")


if __name__ == "__main__":
    demonstrar()