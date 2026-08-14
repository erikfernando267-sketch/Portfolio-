"""
Processamento de vendas com listas, dicionários e funções.

O programa permite:
    - calcular o total de cada venda;
    - buscar vendas por cliente ou produto;
    - filtrar vendas por vendedor e categoria;
    - agrupar vendas por categoria;
    - calcular o faturamento total;
    - gerar ranking de vendedores.
"""

from typing import TypedDict


class Venda(TypedDict):
    id: int
    cliente: str
    vendedor: str
    produto: str
    categoria: str
    quantidade: int
    preco_unitario: float
    data: str


VENDAS: list[Venda] = [
    {
        "id": 1,
        "cliente": "Ana Souza",
        "vendedor": "Carlos",
        "produto": "Notebook",
        "categoria": "Eletrônicos",
        "quantidade": 1,
        "preco_unitario": 3500.00,
        "data": "2026-08-01",
    },
    {
        "id": 2,
        "cliente": "Bruno Lima",
        "vendedor": "Marina",
        "produto": "Mouse sem fio",
        "categoria": "Acessórios",
        "quantidade": 2,
        "preco_unitario": 120.00,
        "data": "2026-08-02",
    },
    {
        "id": 3,
        "cliente": "Carla Mendes",
        "vendedor": "Carlos",
        "produto": "Teclado mecânico",
        "categoria": "Acessórios",
        "quantidade": 1,
        "preco_unitario": 280.00,
        "data": "2026-08-03",
    },
    {
        "id": 4,
        "cliente": "Diego Alves",
        "vendedor": "João",
        "produto": "Monitor 24 polegadas",
        "categoria": "Eletrônicos",
        "quantidade": 2,
        "preco_unitario": 950.00,
        "data": "2026-08-04",
    },
    {
        "id": 5,
        "cliente": "Elisa Rocha",
        "vendedor": "Marina",
        "produto": "Cadeira de escritório",
        "categoria": "Móveis",
        "quantidade": 1,
        "preco_unitario": 850.00,
        "data": "2026-08-05",
    },
    {
        "id": 6,
        "cliente": "Felipe Costa",
        "vendedor": "João",
        "produto": "Webcam",
        "categoria": "Eletrônicos",
        "quantidade": 1,
        "preco_unitario": 430.00,
        "data": "2026-08-06",
    },
]


def calcular_total_venda(venda: Venda) -> float:
    """Calcula o valor total de uma venda."""
    return venda["quantidade"] * venda["preco_unitario"]


def buscar_vendas(vendas: list[Venda], termo: str) -> list[Venda]:
    """Busca vendas por cliente ou produto."""
    termo = termo.strip().lower()

    if not termo:
        return []

    return [
        venda
        for venda in vendas
        if (
            termo in venda["cliente"].lower()
            or termo in venda["produto"].lower()
        )
    ]


def filtrar_por_vendedor(
    vendas: list[Venda],
    vendedor: str,
) -> list[Venda]:
    """Retorna as vendas de um determinado vendedor."""
    vendedor = vendedor.strip().lower()

    return [
        venda
        for venda in vendas
        if venda["vendedor"].lower() == vendedor
    ]


def filtrar_por_categoria(
    vendas: list[Venda],
    categoria: str,
) -> list[Venda]:
    """Retorna as vendas de uma determinada categoria."""
    categoria = categoria.strip().lower()

    return [
        venda
        for venda in vendas
        if venda["categoria"].lower() == categoria
    ]


def agrupar_por_categoria(
    vendas: list[Venda],
) -> dict[str, list[Venda]]:
    """Agrupa as vendas por categoria."""
    grupos: dict[str, list[Venda]] = {}

    for venda in vendas:
        categoria = venda["categoria"]

        if categoria not in grupos:
            grupos[categoria] = []

        grupos[categoria].append(venda)

    return grupos


def faturamento_total(vendas: list[Venda]) -> float:
    """Calcula o faturamento total."""
    total = 0.0

    for venda in vendas:
        total += calcular_total_venda(venda)

    return total


def faturamento_por_vendedor(
    vendas: list[Venda],
) -> dict[str, float]:
    """Calcula o faturamento de cada vendedor."""
    faturamento: dict[str, float] = {}

    for venda in vendas:
        vendedor = venda["vendedor"]
        total_venda = calcular_total_venda(venda)

        if vendedor not in faturamento:
            faturamento[vendedor] = 0.0

        faturamento[vendedor] += total_venda

    return faturamento


def formatar_moeda(valor: float) -> str:
    """Formata um número como moeda brasileira."""
    valor_formatado = f"{valor:,.2f}"

    valor_formatado = (
        valor_formatado
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    return f"R$ {valor_formatado}"


def exibir_vendas(vendas: list[Venda]) -> None:
    """Exibe as vendas de forma organizada."""
    if not vendas:
        print("Nenhuma venda encontrada.")
        return

    for venda in vendas:
        total = calcular_total_venda(venda)

        print(
            f"#{venda['id']} | "
            f"{venda['produto']} | "
            f"Cliente: {venda['cliente']} | "
            f"Quantidade: {venda['quantidade']} | "
            f"Total: {formatar_moeda(total)}"
        )


def demonstrar() -> None:
    """Executa exemplos das funcionalidades do programa."""

    print("PROCESSAMENTO DE VENDAS")
    print("=" * 70)

    print("\nTodas as vendas:")
    exibir_vendas(VENDAS)

    print("\nBusca por 'monitor':")
    exibir_vendas(
        buscar_vendas(VENDAS, "monitor")
    )

    print("\nVendas do vendedor Carlos:")
    exibir_vendas(
        filtrar_por_vendedor(VENDAS, "Carlos")
    )

    print("\nVendas da categoria Eletrônicos:")
    exibir_vendas(
        filtrar_por_categoria(VENDAS, "Eletrônicos")
    )

    print("\nFaturamento por categoria:")

    vendas_por_categoria = agrupar_por_categoria(VENDAS)

    for categoria, vendas in vendas_por_categoria.items():
        total = faturamento_total(vendas)

        print(
            f"- {categoria}: "
            f"{formatar_moeda(total)}"
        )

    print("\nRanking de vendedores:")

    faturamentos = faturamento_por_vendedor(VENDAS)

    ranking = sorted(
        faturamentos.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    for posicao, (vendedor, total) in enumerate(
        ranking,
        start=1,
    ):
        print(
            f"{posicao}º - {vendedor}: "
            f"{formatar_moeda(total)}"
        )

    total_geral = faturamento_total(VENDAS)

    print(
        f"\nFaturamento total: "
        f"{formatar_moeda(total_geral)}"
    )


if __name__ == "__main__":
    demonstrar()