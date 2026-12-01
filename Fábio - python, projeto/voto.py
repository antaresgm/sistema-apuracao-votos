# PROJETO 11 - APURAÇÃO DE VOTAÇÃO
# Cadastra as opções de votação
opcoes = {
    1: "Ponte Estaiada",
    2: "Parque Potycabana",
    3: "Parque Cidadania",
    4: "Encontro dos Rios",
    5: "Parque Zoobotânico"
}

# Define o critério de desempate
K = 52

# Armazena os votos iniciais do projeto
votos_iniciais = {
    1: 2,
    2: 1,
    3: 4,
    4: 0,
    5: 17
}

# Armazena os votos em branco e nulos iniciais
brancos_iniciais = 4
nulos_iniciais = 2

# Cria as variáveis que armazenam os votos atuais
votos = votos_iniciais.copy()
brancos = brancos_iniciais
nulos = nulos_iniciais


# [IA] Calcula o total de votos válidos
# Autor: Almir de Sousa
def total_validos(votos_atual=None):
    """Retorna a quantidade total de votos válidos."""
    if votos_atual is None:
        votos_atual = votos

    total = 0

    for quantidade in votos_atual.values():
        total += quantidade

    return total


# Calcula o total de cédulas
# Autor: Almir de Sousa
def total_cedulas(votos_atual=None, brancos_atual=None,
                  nulos_atual=None):
    """Retorna a quantidade total de cédulas contabilizadas."""
    if votos_atual is None:
        votos_atual = votos

    if brancos_atual is None:
        brancos_atual = brancos

    if nulos_atual is None:
        nulos_atual = nulos

    return (
        total_validos(votos_atual)
        + brancos_atual
        + nulos_atual
    )


# Calcula os percentuais de cada opção
# Autor: Leticia Sousa
def calcular_percentuais(votos_atual=None):
    """Calcula o percentual de votos de cada opção."""
    if votos_atual is None:
        votos_atual = votos

    total = total_validos(votos_atual)
    percentuais = {}

    for numero in opcoes:
        if total == 0:
            percentuais[numero] = 0
        else:
            percentuais[numero] = (
                votos_atual[numero] / total
            ) * 100

    return percentuais


# [IA] Aplica o critério de desempate usando o valor K
# Autor: Almir de Sousa
def resolver_empate(empatados):
    """Escolhe a opção empatada mais próxima da prioridade do K."""
    prioridade = (K % len(opcoes)) + 1

    vencedor = empatados[0]
    menor_distancia = abs(vencedor - prioridade)

    for numero in empatados:
        distancia = abs(numero - prioridade)

        if distancia < menor_distancia:
            vencedor = numero
            menor_distancia = distancia

        elif distancia == menor_distancia and numero < vencedor:
            vencedor = numero

    return vencedor


# [IA] Identifica o vencedor sem utilizar max()
# Autor: Samuel Rodrigues
def identificar_vencedor(votos_atual=None):
    """Identifica a opção vencedora ou aplica o desempate."""
    if votos_atual is None:
        votos_atual = votos

    total = total_validos(votos_atual)

    if total == 0:
        return None

    maior_votacao = -1

    for quantidade in votos_atual.values():
        if quantidade > maior_votacao:
            maior_votacao = quantidade

    empatados = []

    for numero, quantidade in votos_atual.items():
        if quantidade == maior_votacao:
            empatados.append(numero)

    if len(empatados) == 1:
        return empatados[0]

    return resolver_empate(empatados)


# Classifica a entrada recebida durante a votação
# Autor: Leticia Sousa
def classificar_entrada(entrada):
    """Verifica se a entrada representa voto válido, branco ou nulo."""
    entrada = entrada.strip().upper()

    if entrada == "M":
        return "menu"

    try:
        numero = int(entrada)
    except ValueError:
        return None

    if numero == 0:
        return "branco"

    if numero in opcoes:
        return numero

    return "nulo"


# Exibe as opções disponíveis para votação
# Autor: Leticia Sousa
def exibir_opcoes():
    """Mostra as opções disponíveis para os eleitores."""
    print("\nOPÇÕES DE VOTAÇÃO")

    for numero, nome in opcoes.items():
        print(f"{numero} - {nome}")

    print("0 - Voto em branco")
    print("Outro número - Voto nulo")
    print("M - Voltar ao menu principal")


# Registra e contabiliza um voto
# Autor: Almir de Sousa
def apurar_votos(resultado, votos_atual=None,
                 brancos_atual=None, nulos_atual=None):
    """Atualizar a contagem conforme a classificação do voto."""
    if votos_atual is None:
        votos_atual = votos

    if brancos_atual is None:
        brancos_atual = brancos

    if nulos_atual is None:
        nulos_atual = nulos

    if isinstance(resultado, int):
        votos_atual[resultado] += 1

    elif resultado == "branco":
        brancos_atual += 1

    elif resultado == "nulo":
        nulos_atual += 1

    return votos_atual, brancos_atual, nulos_atual


# Registra um voto e retorna ao menu
# Autor: Leticia Sousa
def realizar_votacao():
    """Recebe uma entrada e registra o voto quando ela é válida."""
    global brancos, nulos

    exibir_opcoes()

    while True:
        entrada = input("\nDigite o número do seu voto: ")
        resultado = classificar_entrada(entrada)

        if resultado is None:
            print("Entrada inválida! Digite um número.")
            continue

        if resultado == "menu":
            print("Retornando ao menu principal...")
            return

        votos_atualizados, brancos_atualizados, nulos_atualizados = (
            apurar_votos(resultado)
        )

        # Atualiza os totais do sistema
        votos.update(votos_atualizados)
        brancos = brancos_atualizados
        nulos = nulos_atualizados

        if isinstance(resultado, int):
            print(f"Voto registrado para {opcoes[resultado]}!")
        elif resultado == "branco":
            print("Voto em branco registrado!")
        else:
            print("Voto nulo registrado!")

        return


# Exibe o resumo geral da votação
# Autor: Samuel Rodrigues
def exibir_resumo():
    """Apresenta a quantidade de votos válidos, brancos e nulos."""
    print("\nRESUMO DA VOTAÇÃO")
    print("-" * 45)

    for numero, nome in opcoes.items():
        print(f"{nome:<25} {votos[numero]:>5} voto(s)")

    print("-" * 45)
    print(f"{'Votos válidos:':<25} {total_validos():>5}")
    print(f"{'Votos em branco:':<25} {brancos:>5}")
    print(f"{'Votos nulos:':<25} {nulos:>5}")
    print(f"{'Total de cédulas:':<25} {total_cedulas():>5}")


# Exibe os percentuais de votos válidos
# Autor: Leticia Sousa
def exibir_percentuais():
    """Mostra o percentual de votos recebido por cada opção."""
    percentuais = calcular_percentuais()

    print("\nPERCENTUAIS DA VOTAÇÃO")
    print("-" * 45)

    for numero, nome in opcoes.items():
        print(f"{nome:<25} {percentuais[numero]:>7.2f}%")


# Exibe o vencedor da votação
# Autor: Samuel Rodrigues
def exibir_vencedor():
    """Apresenta a opção vencedora e informa se houve empate."""
    vencedor = identificar_vencedor()

    print("\nRESULTADO DA VOTAÇÃO")

    if vencedor is None:
        print("Ainda não existem votos válidos.")
        return

    quantidade_vencedora = votos[vencedor]
    empatados = []

    for numero, quantidade in votos.items():
        if quantidade == quantidade_vencedora:
            empatados.append(numero)

    if len(empatados) > 1:
        print("Empate identificado!")
        print("Critério de desempate pelo K aplicado.")
    else:
        print("Não houve empate.")

    print(f"Vencedor: {opcoes[vencedor]}")
    print(f"Quantidade de votos: {votos[vencedor]}")


# Exibe um gráfico textual com a quantidade de votos
# Autor: Samuel Rodrigues
def exibir_grafico(votos_atual=None):
    """Apresenta um gráfico de barras textual da votação."""
    if votos_atual is None:
        votos_atual = votos

    print("\nGRÁFICO DE VOTAÇÃO")
    print("-" * 45)

    for numero, nome in opcoes.items():
        quantidade = votos_atual[numero]
        barras = "*" * quantidade

        print(f"{nome:<25} | {barras} {quantidade}")


# Exibe todos os resultados da votação
# Autor: Samuel Rodrigues
def exibir_resultado_completo():
    """Organiza a exibição do resumo, percentuais, vencedor e gráfico."""
    exibir_resumo()
    exibir_percentuais()
    exibir_vencedor()
    exibir_grafico()


# Reinicia a votação com os valores iniciais
# Autor: Almir de Sousa
def reiniciar_votacao():
    """Restaura os valores iniciais da votação."""
    global votos, brancos, nulos

    votos = votos_iniciais.copy()
    brancos = brancos_iniciais
    nulos = nulos_iniciais

    print("\nVotação reiniciada com sucesso!")
    print("Os valores iniciais foram restaurados.")


# [IA] Simula a retirada de três cédulas sem alterar a votação original
# Autor: Almir de Sousa
def simular_anulacao():
    """Simula a anulação de três cédulas e apresenta o novo resultado."""
    votos_teste = votos.copy()
    brancos_teste = brancos
    nulos_teste = nulos

    print("\nSIMULAÇÃO DE ANULAÇÃO DE TRÊS CÉDULAS")
    print("Informe o conteúdo de cada cédula anulada.")
    print("Use 0 para branco e outro número fora das opções para nulo.")

    anuladas = 0

    while anuladas < 3:
        entrada = input(
            f"\nDigite o voto da cédula {anuladas + 1}: "
        )
        resultado = classificar_entrada(entrada)

        if resultado is None or resultado == "menu":
            print("Entrada inválida para a simulação. Tente novamente.")
            continue

        if isinstance(resultado, int):
            if votos_teste[resultado] == 0:
                print("Não há votos dessa opção para anular.")
                continue
            votos_teste[resultado] -= 1

        elif resultado == "branco":
            if brancos_teste == 0:
                print("Não há votos brancos para anular.")
                continue
            brancos_teste -= 1

        elif resultado == "nulo":
            if nulos_teste == 0:
                print("Não há votos nulos para anular.")
                continue
            nulos_teste -= 1

        anuladas += 1
        print("Cédula anulada na simulação.")

    print("\nRESULTADO APÓS A SIMULAÇÃO")
    print(f"Votos válidos: {total_validos(votos_teste)}")
    print(f"Votos brancos: {brancos_teste}")
    print(f"Votos nulos: {nulos_teste}")

    vencedor = identificar_vencedor(votos_teste)

    if vencedor is None:
        print("Não há vencedor: não existem votos válidos.")
    else:
        print(f"Novo vencedor: {opcoes[vencedor]}")
        print(f"Votos: {votos_teste[vencedor]}")

    print("\nA votação original não foi alterada.")


# Executa o teste 01: registro de voto válido
# Autor: Leticia Sousa
def teste_01():
    """Testa a classificação de um voto válido."""
    resultado = classificar_entrada("1")
    assert resultado == 1
    print("Teste 01: voto válido - APROVADO")


# Executa o teste 02: voto em branco
# Autor: Leticia Sousa
def teste_02():
    """Testa a identificação de um voto em branco."""
    resultado = classificar_entrada("0")
    assert resultado == "branco"
    print("Teste 02: voto em branco - APROVADO")


# Executa o teste 03: voto nulo
# Autor: Leticia Sousa
def teste_03():
    """Testa a identificação de um voto nulo."""
    resultado = classificar_entrada("8")
    assert resultado == "nulo"
    print("Teste 03: voto nulo - APROVADO")


# Executa o teste 04: entrada não numérica
# Autor: Leticia Sousa
def teste_04():
    """Verifica se uma entrada não numérica é considerada inválida."""
    resultado = classificar_entrada("abc")
    assert resultado is None
    print("Teste 04: entrada não numérica - APROVADO")


# [IA] Executa o teste 05: empate entre as duas opções mais votadas
# Autor: Almir de Sousa
def teste_05():
    """Testa o desempate entre as opções 1 e 2."""
    votos_teste = {1: 5, 2: 5, 3: 0, 4: 0, 5: 0}
    vencedor = identificar_vencedor(votos_teste)

    assert vencedor == 2
    print("Teste 05: desempate entre duas opções - APROVADO")


# Executa o teste 06: votação somente com brancos e nulos
# Autor: Almir de Sousa
def teste_06():
    """Verifica se não há vencedor quando não existem votos válidos."""
    votos_teste = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    brancos_teste = 2
    nulos_teste = 3

    vencedor = identificar_vencedor(votos_teste)

    assert total_validos(votos_teste) == 0
    assert vencedor is None
    assert total_cedulas(
        votos_teste, brancos_teste, nulos_teste
    ) == 5

    print("Teste 06: somente brancos e nulos - APROVADO")


# Executa o teste 07: apenas uma opção recebeu votos
# Autor: Samuel Rodrigues
def teste_07():
    """Testa a identificação de um vencedor sem empate."""
    votos_teste = {1: 10, 2: 0, 3: 0, 4: 0, 5: 0}
    vencedor = identificar_vencedor(votos_teste)

    assert vencedor == 1
    print("Teste 07: vencedor sem empate - APROVADO")


# Executa o teste 08: cálculo dos percentuais
# Autor: Leticia Sousa
def teste_08():
    """Verifica o cálculo dos percentuais de votos válidos."""
    votos_teste = {1: 5, 2: 5, 3: 0, 4: 0, 5: 0}
    percentuais = calcular_percentuais(votos_teste)

    assert percentuais[1] == 50
    assert percentuais[2] == 50

    print("Teste 08: cálculo dos percentuais - APROVADO")


# [IA] Executa o teste 09: empate entre todas as opções
# Autor: Almir de Sousa
def teste_09():
    """Verifica se o critério K funciona em um empate geral."""
    votos_teste = {1: 5, 2: 5, 3: 5, 4: 5, 5: 5}
    vencedor = identificar_vencedor(votos_teste)

    assert vencedor == 3
    print("Teste 09: empate entre todas as opções - APROVADO")


# Executa o teste 10: conferência dos dados iniciais
# Autor: Almir de Sousa
def teste_10():
    """Confere a quantidade de votos e cédulas iniciais."""
    votos_teste = votos_iniciais.copy()

    assert total_validos(votos_teste) == 24
    assert total_cedulas(
        votos_teste, brancos_iniciais, nulos_iniciais
    ) == 30

    print("Teste 10: dados iniciais - APROVADO")


# Executa o teste 11: apuração de dez cédulas de exemplo
# Autor: Almir de Sousa
def teste_11():
    """Testa a contagem de dez cédulas de exemplo."""
    cedulas = [
        1, 1, 2, 2, 3,
        3, 3, 5, "branco", "nulo"
    ]

    votos_teste = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    brancos_teste = 0
    nulos_teste = 0

    for cedula in cedulas:
        if isinstance(cedula, int):
            votos_teste, brancos_teste, nulos_teste = apurar_votos(
                cedula, votos_teste, brancos_teste, nulos_teste
            )
        elif cedula == "branco":
            votos_teste, brancos_teste, nulos_teste = apurar_votos(
                "branco", votos_teste, brancos_teste, nulos_teste
            )
        elif cedula == "nulo":
            votos_teste, brancos_teste, nulos_teste = apurar_votos(
                "nulo", votos_teste, brancos_teste, nulos_teste
            )

    assert total_validos(votos_teste) == 8
    assert brancos_teste == 1
    assert nulos_teste == 1
    assert total_cedulas(
        votos_teste, brancos_teste, nulos_teste
    ) == 10

    print("Teste 11: apuração de dez cédulas de exemplo - APROVADO")


# Executa o teste 12: geração do gráfico
# Autor: Samuel Rodrigues
def teste_12():
    """Testa a geração do gráfico textual."""
    votos_teste = {1: 2, 2: 1, 3: 4, 4: 0, 5: 3}

    exibir_grafico(votos_teste)

    assert total_validos(votos_teste) == 10
    print("Teste 12: gráfico de votação - APROVADO")


# Executa todos os testes do sistema
# Autor: Samuel Rodrigues
def executar_testes():
    """Executa os testes definidos para o sistema."""
    print("\nINICIANDO OS TESTES DO SISTEMA")

    teste_01()
    teste_02()
    teste_03()
    teste_04()
    teste_05()
    teste_06()
    teste_07()
    teste_08()
    teste_09()
    teste_10()
    teste_11()
    teste_12()

    print("\nTodos os testes foram executados!")


# Exibe o menu principal do sistema
# Autor: Samuel Rodrigues
def menu_principal():
    """Organiza a execução das funções até o usuário escolher sair."""
    while True:
        print("\n========== SISTEMA DE APURAÇÃO DE VOTOS ==========")
        print("1 - Realizar votação")
        print("2 - Exibir resumo da votação")
        print("3 - Exibir percentuais")
        print("4 - Exibir vencedor")
        print("5 - Exibir gráfico")
        print("6 - Exibir resultado completo")
        print("7 - Reiniciar votação")
        print("8 - Executar testes")
        print("9 - Simular anulação de três cédulas")
        print("0 - Sair")

        escolha = input("\nEscolha uma opção: ").strip()

        if escolha == "1":
            realizar_votacao()

        elif escolha == "2":
            exibir_resumo()

        elif escolha == "3":
            exibir_percentuais()

        elif escolha == "4":
            exibir_vencedor()

        elif escolha == "5":
            exibir_grafico()

        elif escolha == "6":
            exibir_resultado_completo()

        elif escolha == "7":
            reiniciar_votacao()

        elif escolha == "8":
            executar_testes()

        elif escolha == "9":
            simular_anulacao()

        elif escolha == "0":
            print("\nSistema encerrado. Até logo!")
            break

        else:
            print("\nOpção inválida! Tente novamente.")


# Inicia o sistema
# Autor: Samuel Rodrigues
menu_principal()

