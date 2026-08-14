"""
jogo_forca.py
Implementação do Jogo da Forca em Python.
Disciplina: Programação de Computadores
"""

import random

# ── Constantes ────────────────────────────────────────────────────────────────

PALAVRAS = [
    "PYTHON", "PROGRAMACAO", "ESTRUTURA", "ALGORITMO", "VARIAVEL",
    "FUNCAO", "CLASSE", "OBJETO", "LISTA", "DICIONARIO", "LOOP",
    "CONDICIONAL", "RECURSAO", "MODULO", "BIBLIOTECA", "DEPURACAO",
    "COMPILADOR", "INTERPRETADOR", "SINTAXE", "LOGICA", "BOOLEANO",
    "INTEIRO", "DECIMAL", "TEXTO", "OPERADOR",
]

MAX_ERROS = 6

FORCA = [
    """
   -----
   |   |
       |
       |
       |
       |
  ------""",
    """
   -----
   |   |
   O   |
       |
       |
       |
  ------""",
    """
   -----
   |   |
   O   |
   |   |
       |
       |
  ------""",
    """
   -----
   |   |
   O   |
  /|   |
       |
       |
  ------""",
    """
   -----
   |   |
   O   |
  /|\\ |
       |
       |
  ------""",
    """
   -----
   |   |
   O   |
  /|\\ |
  /    |
       |
  ------""",
    """
   -----
   |   |
   O   |
  /|\\ |
  / \\ |
       |
  ------""",
]


# ── Funções ───────────────────────────────────────────────────────────────────

def inicializar_jogo():
    """
    Prepara e retorna o estado inicial de uma nova partida.

    Sorteia aleatoriamente uma palavra da lista PALAVRAS e cria
    as estruturas de dados necessárias para o controle do jogo.

    Returns:
        tuple: (palavra_secreta, palavra_exibida, letras_tentadas, erros)
            - palavra_secreta (str): palavra sorteada para ser adivinhada.
            - palavra_exibida (list): lista de strings com '_' em cada posição.
            - letras_tentadas (set): conjunto vazio para registrar tentativas.
            - erros (int): contador de erros iniciado em zero.
    """
    palavra_secreta = random.choice(PALAVRAS)

    # Lista com uma lacuna '_' por letra — representa o estado visível da palavra.
    # Exemplo: "PYTHON" → ['_', '_', '_', '_', '_', '_']
    palavra_exibida = ["_"] * len(palavra_secreta)

    # Usamos um SET (conjunto) para armazenar as letras tentadas pelo jogador,
    # e não uma lista, por dois motivos principais:
    #
    # 1. UNICIDADE GARANTIDA: o set não permite elementos duplicados por
    #    definição matemática. Se o jogador digitar "A" duas vezes, o set
    #    simplesmente ignora a segunda inserção — sem precisar de nenhuma
    #    verificação manual extra com 'if letra not in lista'.
    #
    # 2. EFICIÊNCIA DE BUSCA (O(1)): verificar se uma letra já foi tentada
    #    com 'letra in letras_tentadas' é uma operação de tempo constante O(1)
    #    em um set (via tabela de dispersão/hash), enquanto em uma lista seria
    #    O(n) — varrendo elemento por elemento. Para este jogo a diferença é
    #    pequena, mas a prática de escolher a estrutura correta é essencial
    #    em sistemas maiores.
    letras_tentadas = set()

    erros = 0
    return palavra_secreta, palavra_exibida, letras_tentadas, erros


def processar_tentativa(letra, palavra_secreta, palavra_exibida, letras_tentadas, erros):
    """
    Processa a letra digitada pelo jogador e atualiza o estado do jogo.

    Verifica se a letra já foi tentada, se ela pertence à palavra secreta
    e atualiza a lista de exibição e o contador de erros conforme o resultado.

    Args:
        letra (str): letra digitada pelo jogador (já em maiúsculo).
        palavra_secreta (str): a palavra que deve ser adivinhada.
        palavra_exibida (list): lista atual com letras reveladas e '_'.
        letras_tentadas (set): conjunto de letras já utilizadas.
        erros (int): quantidade de erros cometidos até o momento.

    Returns:
        tuple: (palavra_exibida, letras_tentadas, erros, mensagem)
            - palavra_exibida (list): lista atualizada com a nova letra revelada.
            - letras_tentadas (set): conjunto atualizado com a nova letra.
            - erros (int): contador de erros atualizado.
            - mensagem (str): feedback textual para exibir ao jogador.
    """
    # Situação 1: letra repetida — o set já a contém
    if letra in letras_tentadas:
        return palavra_exibida, letras_tentadas, erros, \
               f"⚠️  Você já tentou a letra '{letra}'. Escolha outra!"

    # Registra a tentativa no set (duplicatas são ignoradas automaticamente)
    letras_tentadas.add(letra)

    if letra in palavra_secreta:
        # Situação 2: letra correta — revela todas as ocorrências na lista
        for i, caractere in enumerate(palavra_secreta):
            if caractere == letra:
                palavra_exibida[i] = letra
        mensagem = f"✅  Muito bem! A letra '{letra}' está na palavra."
    else:
        erros += 1
        tentativas_restantes = MAX_ERROS - erros

        if tentativas_restantes > 0:
            # Situação 3: letra incorreta com tentativas restantes
            mensagem = (f"❌  Errou! '{letra}' não está na palavra. "
                        f"Você ainda tem {tentativas_restantes} tentativa(s).")
        else:
            # Situação 4: última tentativa esgotada
            mensagem = f"❌  Errou! '{letra}' não está na palavra. Sem mais tentativas!"

    return palavra_exibida, letras_tentadas, erros, mensagem


def exibir_estado(palavra_exibida, letras_tentadas, erros):
    """
    Exibe no terminal o estado atual da partida.

    Mostra o desenho da forca, a palavra com lacunas, as letras
    já tentadas e o placar de erros.

    Args:
        palavra_exibida (list): lista com letras reveladas e '_'.
        letras_tentadas (set): conjunto de letras já utilizadas.
        erros (int): quantidade de erros cometidos até o momento.

    Returns:
        None
    """
    print(FORCA[erros])
    print("\nPalavra :", " ".join(palavra_exibida))
    print("Tentadas:", ", ".join(sorted(letras_tentadas)) if letras_tentadas else "nenhuma")
    print(f"Erros   : {erros}/{MAX_ERROS}\n")


# ── Programa principal ────────────────────────────────────────────────────────

print("=" * 42)
print("        BEM-VINDO AO JOGO DA FORCA!")
print("=" * 42)

# Inicializa o estado da partida via função dedicada
palavra_secreta, palavra_exibida, letras_tentadas, erros = inicializar_jogo()

print(f"\nA palavra tem {len(palavra_secreta)} letras. Boa sorte!\n")

# O while mantém o jogo ativo enquanto:
#   1. o jogador não esgotou as tentativas  → erros < MAX_ERROS
#   2. ainda existem lacunas na palavra     → "_" in palavra_exibida
while erros < MAX_ERROS and "_" in palavra_exibida:

    exibir_estado(palavra_exibida, letras_tentadas, erros)

    chute = input("Digite uma letra: ").strip().upper()

    # Situação 5: entrada inválida (número, símbolo ou mais de um caractere)
    if len(chute) != 1 or not chute.isalpha():
        print("⚠️  Entrada inválida! Digite apenas uma letra do alfabeto.\n")
        continue  # retorna ao início do while sem processar

    # Delega o processamento à função responsável e recebe o estado atualizado
    palavra_exibida, letras_tentadas, erros, mensagem = processar_tentativa(
        chute, palavra_secreta, palavra_exibida, letras_tentadas, erros
    )
    print(mensagem, "\n")

# ── Resultado final ───────────────────────────────────────────────────────────
exibir_estado(palavra_exibida, letras_tentadas, erros)

# Situação 6: vitória — nenhum '_' restante na lista palavra_exibida
if "_" not in palavra_exibida:
    print("=" * 42)
    print(f"  🏆  PARABÉNS! Você acertou: {palavra_secreta}")
    print("=" * 42)

# Situação 7: derrota — erros atingiram MAX_ERROS
else:
    print("=" * 42)
    print(f"  💀  FIM DE JOGO! A palavra era: {palavra_secreta}")
    print("=" * 42)