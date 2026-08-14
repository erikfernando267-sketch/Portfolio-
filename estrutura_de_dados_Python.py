"""
Implementação de Pilha (Stack) e Fila (Queue) usando POO em Python.

Pilha:
    Segue o princípio LIFO (Last In, First Out):
    o último elemento inserido é o primeiro a sair.

Fila:
    Segue o princípio FIFO (First In, First Out):
    o primeiro elemento inserido é o primeiro a sair.
"""

from collections import deque
from typing import Deque, Generic, Iterator, TypeVar


T = TypeVar("T")


class Pilha(Generic[T]):
    """Estrutura de dados LIFO (Last In, First Out)."""

    def __init__(self) -> None:
        self._elementos: list[T] = []

    def empilhar(self, elemento: T) -> None:
        """Adiciona um elemento ao topo da pilha."""
        self._elementos.append(elemento)

    def desempilhar(self) -> T:
        """Remove e retorna o elemento que está no topo da pilha."""
        if self.esta_vazia():
            raise IndexError("Não é possível desempilhar uma pilha vazia.")

        return self._elementos.pop()

    def topo(self) -> T:
        """Retorna o elemento do topo sem removê-lo."""
        if self.esta_vazia():
            raise IndexError("Não é possível consultar uma pilha vazia.")

        return self._elementos[-1]

    def esta_vazia(self) -> bool:
        """Informa se a pilha não possui elementos."""
        return len(self._elementos) == 0

    def tamanho(self) -> int:
        """Retorna a quantidade de elementos armazenados."""
        return len(self._elementos)

    def __len__(self) -> int:
        return self.tamanho()

    def __iter__(self) -> Iterator[T]:
        """Percorre a pilha do topo para a base."""
        return reversed(self._elementos)

    def __repr__(self) -> str:
        return f"Pilha({self._elementos!r})"


class Fila(Generic[T]):
    """Estrutura de dados FIFO (First In, First Out)."""

    def __init__(self) -> None:
        self._elementos: Deque[T] = deque()

    def enfileirar(self, elemento: T) -> None:
        """Adiciona um elemento ao final da fila."""
        self._elementos.append(elemento)

    def desenfileirar(self) -> T:
        """Remove e retorna o primeiro elemento da fila."""
        if self.esta_vazia():
            raise IndexError("Não é possível desenfileirar uma fila vazia.")

        return self._elementos.popleft()

    def frente(self) -> T:
        """Retorna o primeiro elemento sem removê-lo."""
        if self.esta_vazia():
            raise IndexError("Não é possível consultar uma fila vazia.")

        return self._elementos[0]

    def esta_vazia(self) -> bool:
        """Informa se a fila não possui elementos."""
        return len(self._elementos) == 0

    def tamanho(self) -> int:
        """Retorna a quantidade de elementos armazenados."""
        return len(self._elementos)

    def __len__(self) -> int:
        return self.tamanho()

    def __iter__(self) -> Iterator[T]:
        """Percorre a fila do primeiro elemento para o último."""
        return iter(self._elementos)

    def __repr__(self) -> str:
        return f"Fila({list(self._elementos)!r})"


def demonstrar_pilha() -> None:
    """Demonstra o comportamento LIFO da pilha."""
    pilha = Pilha[str]()

    for pagina in ("Página inicial", "Produtos", "Contato"):
        pilha.empilhar(pagina)

    print("PILHA")
    print(f"Estado atual: {pilha}")
    print(f"Topo: {pilha.topo()}")
    print(f"Removido: {pilha.desempilhar()}")
    print(f"Novo topo: {pilha.topo()}")
    print(f"Elementos restantes: {list(pilha)}")


def demonstrar_fila() -> None:
    """Demonstra o comportamento FIFO da fila."""
    fila = Fila[str]()

    for cliente in ("Ana", "Bruno", "Carla"):
        fila.enfileirar(cliente)

    print("\nFILA")
    print(f"Estado atual: {fila}")
    print(f"Frente: {fila.frente()}")
    print(f"Atendido: {fila.desenfileirar()}")
    print(f"Nova frente: {fila.frente()}")
    print(f"Elementos restantes: {list(fila)}")


if __name__ == "__main__":
    demonstrar_pilha()
    demonstrar_fila()