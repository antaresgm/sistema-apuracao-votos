
# ============================================================
# PROJETO 11 - SISTEMA DE APURACAO DE VOTOS
# Melhor ponto turistico de Teresina - PI
# Criterio de desempate: K = 7
# ============================================================

opcoes = {
    1: "Ponte Estaiada",
    2: "Parque Potycabana",
    3: "Parque Cidadania",
    4: "Encontro dos Rios",
    5: "Parque Zoobotanico"
}

K = 7

# VOTOS INICIAIS INFORMADOS
votos = {
    1: 2,
    2: 1,
    3: 4,
    4: 0,
    5: 17
}

brancos = 4
nulos = 2


# ============================================================
# FUNCOES DE APURACAO
# ============================================================

def total_validos(dados):
    return sum(dados.values())


def calcular_percentuais(dados):
    total = total_validos(dados)
    percentuais = {}

    for numero in dados:
        if total > 0:
            percentuais[numero] = dados[numero] / total * 100
        else:
            percentuais[numero] = 0

    return percentuais


def identificar_vencedor(dados):
    maior = max(dados.values())

    if maior == 0:
        return None

    empatados = [
        numero for numero in dados
        if dados[numero] == maior
    ]

    if len(empatados) == 1:
        return empatados[0]

    prioridade = (K % len(opcoes)) + 1

    vencedor = min(
        empatados,
        key=lambda numero: (abs(numero - prioridade), numero)
    )

    return vencedor


def classificar_entrada(entrada):
    try:
        voto = int(entrada)
    except ValueError:
        return "invalido"

    if voto == 0:
        return "branco"
    elif voto in opcoes:
        return "valido"
    else:
        return "nulo"


# ============================================================
# OPCOES DE VOTACAO
# ============================================================

def mostrar_opcoes_voto():
    print("\n====== OPCOES DE VOTACAO ======")

    for numero, nome in opcoes.items():
        print(f"{numero} - {nome}")

    print("0 - Voto em branco")
    print("M - Voltar ao menu principal")


# ============================================================
# REALIZAR VOTACAO
# RETORNO AUTOMATICO AO MENU PRINCIPAL
# ============================================================

def realizar_votacao():
    global brancos, nulos

    mostrar_opcoes_voto()

    entrada = input("\nDigite seu voto: ").strip()

    if entrada.upper() == "M":
        return

    tipo = classificar_entrada(entrada)

    if tipo == "invalido":
        print("\nEntrada invalida! Digite um numero.")
        print("Retornando ao menu principal...")
        return

    if tipo == "valido":
        numero = int(entrada)
        votos[numero] += 1
        print("\nVoto registrado para:", opcoes[numero])

    elif tipo == "branco":
        brancos += 1
        print("\nVoto em branco registrado.")

    elif tipo == "nulo":
        nulos += 1
        print("\nVoto nulo registrado.")

    print("Retornando ao menu principal...")


# ============================================================
# EXIBIR RESUMO
# ============================================================

def exibir_resumo():
    validos = total_validos(votos)
    total = validos + brancos + nulos

    print("\n========== RESUMO DA VOTACAO ==========")
    print("Total de cedulas:", total)
    print("Votos validos:", validos)
    print("Votos brancos:", brancos)
    print("Votos nulos:", nulos)

    print("\nVOTOS POR OPCAO:")

    for numero, nome in opcoes.items():
        print(f"{numero} - {nome}: {votos[numero]} votos")

    input("\nPressione ENTER para voltar ao menu...")


# ============================================================
# EXIBIR PERCENTUAIS
# ============================================================

def exibir_percentuais():
    validos = total_validos(votos)
    percentuais = calcular_percentuais(votos)

    print("\n====== PERCENTUAIS DE VOTOS ======")

    if validos == 0:
        print("Ainda nao existem votos validos.")
    else:
        ordem = sorted(
            opcoes,
            key=lambda numero: (-percentuais[numero], numero)
        )

        for numero in ordem:
            print(
                f"{opcoes[numero]}: "
                f"{percentuais[numero]:.2f}% "
                f"({votos[numero]} votos)"
            )

    print("\nVotos brancos:", brancos)
    print("Votos nulos:", nulos)

    input("\nPressione ENTER para voltar ao menu...")


# ============================================================
# IDENTIFICAR VENCEDOR
# ============================================================

def exibir_vencedor():
    vencedor = identificar_vencedor(votos)

    print("\n====== VENCEDOR DA VOTACAO ======")

    if vencedor is None:
        print("Nao houve votos validos.")
    else:
        print("Vencedor:", opcoes[vencedor])
        print("Quantidade de votos:", votos[vencedor])

        empatados = [
            n for n in votos
            if votos[n] == max(votos.values())
        ]

        if len(empatados) > 1:
            prioridade = (K % len(opcoes)) + 1
            print("Houve empate entre as opcoes mais votadas.")
            print("Prioridade calculada:", prioridade)
            print("Desempate realizado pelo criterio K = 7.")

    input("\nPressione ENTER para voltar ao menu...")


# ============================================================
# GRAFICO DE VOTOS
# ============================================================

def exibir_grafico(dados):
    print("\n====== GRAFICO DE VOTOS ======")

    for numero, nome in opcoes.items():
        barras = "*" * dados[numero]
        print(f"{nome}: {barras} ({dados[numero]})")


# ============================================================
# RESULTADO COMPLETO
# ============================================================

def exibir_resultado_completo():
    exibir_resumo_sem_pausa(votos, brancos, nulos)
    exibir_percentuais_sem_pausa(votos, brancos, nulos)
    exibir_vencedor_sem_pausa(votos)
    exibir_grafico(votos)

    input("\nPressione ENTER para voltar ao menu...")


def exibir_resumo_sem_pausa(dados, b, n):
    validos = total_validos(dados)

    print("\n====== RESUMO DA VOTACAO ======")
    print("Total de cedulas:", validos + b + n)
    print("Votos validos:", validos)
    print("Votos brancos:", b)
    print("Votos nulos:", n)

    for numero, nome in opcoes.items():
        print(f"{nome}: {dados[numero]} votos")


def exibir_percentuais_sem_pausa(dados, b, n):
    percentuais = calcular_percentuais(dados)

    print("\n====== PERCENTUAIS ======")

    ordem = sorted(
        opcoes,
        key=lambda numero: (-percentuais[numero], numero)
    )

    if total_validos(dados) == 0:
        print("Nao existem votos validos.")
    else:
        for numero in ordem:
            print(
                f"{opcoes[numero]}: "
                f"{percentuais[numero]:.2f}%"
            )

    print("Brancos:", b)
    print("Nulos:", n)


def exibir_vencedor_sem_pausa(dados):
    vencedor = identificar_vencedor(dados)

    print("\n====== VENCEDOR ======")

    if vencedor is None:
        print("Nao houve votos validos.")
    else:
        print(opcoes[vencedor])
        print("Votos:", dados[vencedor])


# ============================================================
# FUNCOES AUXILIARES PARA OS 12 TESTES
# ============================================================

def apurar_teste(entradas):
    dados = {n: 0 for n in opcoes}
    b = 0
    nulos_teste = 0

    for entrada in entradas:
        tipo = classificar_entrada(str(entrada))

        if tipo == "valido":
            dados[int(entrada)] += 1
        elif tipo == "branco":
            b += 1
        elif tipo == "nulo":
            nulos_teste += 1

    return dados, b, nulos_teste


def mostrar_teste(numero, descricao, entradas):
    dados, b, n = apurar_teste(entradas)

    print("\n====================================")
    print("TESTE", numero, "-", descricao)
    print("====================================")

    exibir_resumo_sem_pausa(dados, b, n)
    exibir_percentuais_sem_pausa(dados, b, n)
    exibir_vencedor_sem_pausa(dados)
    exibir_grafico(dados)

    return dados, b, n


def finalizar_teste(numero, passou):
    print("\nResultado do teste", numero)

    if passou:
        print("TESTE PASSOU!")
    else:
        print("TESTE FALHOU!")

    input("\nPressione ENTER para voltar aos testes...")


# ============================================================
# TESTE 01 - VOTO VALIDO
# ============================================================

def teste_01():
    dados, b, n = mostrar_teste(
        1, "Registro de voto valido", [1]
    )

    passou = dados[1] == 1 and b == 0 and n == 0
    finalizar_teste(1, passou)


# ============================================================
# TESTE 02 - VOTO BRANCO
# ============================================================

def teste_02():
    dados, b, n = mostrar_teste(
        2, "Registro de voto branco", [0]
    )

    passou = b == 1 and total_validos(dados) == 0
    finalizar_teste(2, passou)


# ============================================================
# TESTE 03 - VOTO NULO
# ============================================================

def teste_03():
    dados, b, n = mostrar_teste(
        3, "Registro de voto nulo", [8]
    )

    passou = n == 1 and total_validos(dados) == 0
    finalizar_teste(3, passou)


# ============================================================
# TESTE 04 - ENTRADA NAO NUMERICA
# ============================================================

def teste_04():
    print("\n====== TESTE 04 - ENTRADA NAO NUMERICA ======")

    entrada_errada = "abc"
    entrada_correta = "2"

    print("Entrada:", entrada_errada)
    print("Resultado:", classificar_entrada(entrada_errada))

    print("\nEntrada:", entrada_correta)
    print("Resultado:", classificar_entrada(entrada_correta))

    passou = (
        classificar_entrada(entrada_errada) == "invalido"
        and classificar_entrada(entrada_correta) == "valido"
    )

    finalizar_teste(4, passou)


# ============================================================
# TESTE 05 - EMPATE ENTRE AS DUAS MAIS VOTADAS
# ============================================================

def teste_05():
    entradas = (
        [1] * 10 + [2] * 10 +
        [3] * 4 + [4] * 3 + [5] * 3
    )

    dados, b, n = mostrar_teste(
        5, "Empate entre as opcoes 1 e 2", entradas
    )

    passou = identificar_vencedor(dados) == 2
    finalizar_teste(5, passou)


# ============================================================
# TESTE 06 - SOMENTE BRANCOS E NULOS
# ============================================================

def teste_06():
    entradas = [0] * 15 + [8] * 15

    dados, b, n = mostrar_teste(
        6, "Somente votos brancos e nulos", entradas
    )

    passou = (
        b == 15 and n == 15
        and total_validos(dados) == 0
    )

    finalizar_teste(6, passou)


# ============================================================
# TESTE 07 - APENAS UMA OPCAO RECEBE VOTOS
# ============================================================

def teste_07():
    dados, b, n = mostrar_teste(
        7, "Somente a opcao 1 recebe votos", [1] * 10
    )

    passou = (
        dados[1] == 10
        and sum(dados.values()) == 10
        and identificar_vencedor(dados) == 1
    )

    finalizar_teste(7, passou)


# ============================================================
# TESTE 08 - CALCULO DE PERCENTUAIS
# ============================================================

def teste_08():
    entradas = [1] * 5 + [2] * 3 + [3] * 2

    dados, b, n = mostrar_teste(
        8, "Calculo de percentuais", entradas
    )

    percentuais = calcular_percentuais(dados)

    passou = (
        round(percentuais[1], 2) == 50.00
        and round(percentuais[2], 2) == 30.00
        and round(percentuais[3], 2) == 20.00
    )

    finalizar_teste(8, passou)


# ============================================================
# TESTE 09 - TODAS AS OPCOES EMPATADAS
# ============================================================

def teste_09():
    entradas = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5]

    dados, b, n = mostrar_teste(
        9, "Todas as opcoes empatadas", entradas
    )

    passou = identificar_vencedor(dados) == 3
    finalizar_teste(9, passou)


# ============================================================
# TESTE 10 - DADOS REAIS DO PROJETO
# ============================================================

def teste_10():
    entradas = (
        [1] * 2 +
        [2] * 1 +
        [3] * 4 +
        [5] * 17 +
        [0] * 4 +
        [8] * 2
    )

    dados, b, n = mostrar_teste(
        10, "Dados reais da votacao do projeto", entradas
    )

    passou = (
        dados == {1: 2, 2: 1, 3: 4, 4: 0, 5: 17}
        and b == 4
        and n == 2
        and identificar_vencedor(dados) == 5
    )

    finalizar_teste(10, passou)


# ============================================================
# TESTE 11 - APURACAO MANUAL DE 10 CEDULAS
# ============================================================

def teste_11():
    print("\n====== TESTE 11 - DEZ CEDULAS REAIS ======")
    print("Digite os votos das 10 cedulas.")
    print("0 = branco | 1 a 5 = opcao | outro numero = nulo")

    entradas = []

    for i in range(10):
        while True:
            entrada = input(
                f"Digite o voto da cedula {i + 1}: "
            ).strip()

            tipo = classificar_entrada(entrada)

            if tipo == "invalido":
                print("Entrada invalida. Digite novamente.")
            else:
                entradas.append(entrada)
                break

    dados, b, n = mostrar_teste(
        11, "Apuracao manual de dez cedulas", entradas
    )

    print("\nConfira os resultados com sua contagem manual.")
    print("O programa apresentou a apuracao acima.")

    input("\nPressione ENTER para voltar aos testes...")


# ============================================================
# TESTE 12 - GRAFICO DE VOTOS
# ============================================================

def teste_12():
    entradas = [1] * 2 + [2] * 1 + [3] * 3 + [5] * 4

    dados, b, n = mostrar_teste(
        12, "Exibicao do grafico de votos", entradas
    )

    finalizar_teste(12, True)


# ============================================================
# MENU DOS 12 TESTES
# ============================================================

def menu_testes():
    while True:
        print("\n========== MENU DE TESTES ==========")

        for numero in range(1, 13):
            print(f"{numero} - Executar teste {numero}")

        print("0 - Voltar ao menu principal")

        escolha = input("\nEscolha o teste: ").strip()

        testes = {
            "1": teste_01,
            "2": teste_02,
            "3": teste_03,
            "4": teste_04,
            "5": teste_05,
            "6": teste_06,
            "7": teste_07,
            "8": teste_08,
            "9": teste_09,
            "10": teste_10,
            "11": teste_11,
            "12": teste_12
        }

        if escolha == "0":
            return

        elif escolha in testes:
            testes[escolha]()

        else:
            print("Opcao invalida!")
            input("Pressione ENTER para continuar...")


# ============================================================
# MENU PRINCIPAL
# ============================================================

def menu_principal():
    while True:
        print("\n======================================")
        print("     SISTEMA DE APURACAO DE VOTOS")
        print("======================================")
        print("1 - Realizar votacao")
        print("2 - Exibir resultado completo")
        print("3 - Exibir resumo da votacao")
        print("4 - Calcular percentuais")
        print("5 - Identificar vencedor")
        print("6 - Executar os 12 testes")
        print("0 - Encerrar programa")

        escolha = input("\nEscolha uma opcao: ").strip()

        if escolha == "1":
            realizar_votacao()

        elif escolha == "2":
            exibir_resultado_completo()

        elif escolha == "3":
            exibir_resumo()

        elif escolha == "4":
            exibir_percentuais()

        elif escolha == "5":
            exibir_vencedor()

        elif escolha == "6":
            menu_testes()

        elif escolha == "0":
            print("\nPrograma encerrado!")
            break

        else:
            print("\nOpcao invalida!")
            input("Pressione ENTER para continuar...")


# ============================================================
# INICIO DO PROGRAMA
# ============================================================

menu_principal()
