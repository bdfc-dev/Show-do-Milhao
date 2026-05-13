import json
import random



def carregar_perguntas():
    with open("./perguntas.json", "r", encoding="utf-8") as arq:
        arquivo = json.load(arq)
        return arquivo #faltava o return na função



def selecionar_por_dificuldade(perguntas, nivel):
    perguntas_filtradas = []  # Cria uma lista vazia para guardar as perguntas filtradas
    for questao in perguntas:  # Percorre cada pergunta na lista de perguntas
        if (questao["dificuldade"] == nivel):  # Verifica se a dificuldade da pergunta é igual ao nível desejado
            perguntas_filtradas.append(questao)  # Adiciona a pergunta à lista de perguntas filtradas
    return perguntas_filtradas #faltava o return na função

def embaralhar_alternativas(alternativas, letra_correta):
    lista_inicial = []
    for opcao in alternativas:
        letra = opcao[0].lower() #Pega a primeira letra da opcao e a converte para minúscula.
        texto = opcao[3:].strip() #Pega a parte da string a partir do quarto caractere (índice 3) e remove espaços em branco extras do início e do final do texto.
        lista_inicial.append({"letra": letra, "texto": texto})

    texto_correto = "" #Essa variável armazenará o texto da alternativa correta.

    for opcao in lista_inicial:
        if (opcao["letra"] == letra_correta.lower()): #Verifica se a letra da alternativa atual é igual à alternativa correta.
            texto_correto = opcao["texto"] #Se a letra corresponder, armazena o texto dessa alternativa
            break

    random.shuffle(lista_inicial)

    letras_novas = ['a', 'b', 'c', 'd']
    alternativas_finais = []
    nova_letra_correta = ''

    for i in range(len(lista_inicial)):
        alt_texto = lista_inicial[i]["texto"] #Obtém o texto da alternativa na posição i.
        nova_letra = letras_novas[i] #Nova letra para essa alternativa da lista letras_novas.
        alternativas_finais.append(f"{nova_letra}) {alt_texto}")

        if (alt_texto == texto_correto): #Verificação do texto da alternativa atual
            nova_letra_correta = nova_letra

    return alternativas_finais, nova_letra_correta

def mostrar_pergunta(pergunta, numero):
    print(f"\nPergunta {numero}: {pergunta['texto']}") # f-string (formatação de string literal) 
    for op in pergunta['alternativas']: 
        print(op)

def usar_pulo(pulos_restantes):
    if (pulos_restantes > 0):
        pulos_restantes -= 1
        print("Você pulou esta pergunta.")
        return True, pulos_restantes
    else:
        print("Você não tem mais pulos disponíveis.")
        return False, pulos_restantes

def usar_cartas(alternativas, correta, cartas_usadas):
    if cartas_usadas:
        print("Você já utilizou a ajuda das cartas.")
        return alternativas, cartas_usadas

    num_remover = random.randint(1, 4) # gera um número inteiro aleatório dentro de um intervalo que você escolher.

    # Criar uma lista das alternativas incorretas
    incorretas = []
    for opcoes in alternativas:
        letra = opcoes[0].lower()
        if (letra != correta.lower()):
            incorretas.append(opcoes)

    # Ajusta para não remover mais do que existe
    if (num_remover > len(incorretas)):
        num_remover = len(incorretas)

    # Embaralha as incorretas
    for i in range(len(incorretas) - 1, 0, -1):
        x = random.randint(0, i) #random.randint --- Gera um número inteiro aleatório dentro do intervalo.
        incorretas[i], incorretas[x] = incorretas[x], incorretas[i]

    # Pega as alternativas para remover
    removidas = []
    for i in range(num_remover):
        removidas.append(incorretas[i])

    # Criação da lista final sem as removidas
    restantes = []
    for opcoes in alternativas:
        if (opcoes not in removidas): # not in --- verifica se um valor NÃO está dentro de uma coleção
            restantes.append(opcoes) 

    print(f"A carta eliminou {num_remover} alternativa(s) incorreta(s).")

    return restantes, True

def verificar_resposta(resposta, correta):
    if (resposta.lower() == correta.lower()):
        return True
    else:
        return False

def controle_pontuacao(numero_pergunta):
    if (numero_pergunta <= 3):
        return 1000
    elif (numero_pergunta == 4):
        return 2000
    elif (numero_pergunta == 5):
        return 5000
    elif (numero_pergunta <= 9):
        return 10000
    elif (numero_pergunta <= 12):
        return 50000
    elif (numero_pergunta == 13):
        return 100000
    elif (numero_pergunta == 14):
        return 200000
    elif (numero_pergunta == 15):
        return 500000
    else:
        return 0

# Finaliza o jogo ---- GUILHERME
def finalizar_jogo(pontuacao):
    print(f"\nFim de jogo! Você acumulou R$ {pontuacao} em prêmios.")
    exit()

def analisa_resposta(): #ANALISAR AS RESPOSTAS
    while True:
        resposta = input("Digite sua resposta (a/b/c/d): ").strip().lower()
        if resposta in ['a', 'b', 'c', 'd']: #Verifica se o valor atual da variável "resposta" está presente na lista ['a', 'b', 'c', 'd'].
            return resposta
        print("Resposta inválida! Digite apenas 'a', 'b', 'c' ou 'd'.")

def continuar_jogo(pontuacao):
    while True:
        continuar_jogo_opcao = int(input("Você deseja parar de jogar? (Digite 1 - Sim e 2 - Não) "))
        if continuar_jogo_opcao == 1:
            print(f"\nVocê optou por parar. Fim de Jogo! Você acumulou o total de R$ {pontuacao}.")
            exit()
        elif continuar_jogo_opcao == 2:
            print("\nVocê optou por continuar o Jogo!")
            break
        else:
            print("\nOpção inválida. Por favor, digite 1 para parar ou 2 para continuar.")
        
def iniciar_jogo():
    todas = carregar_perguntas()
    perguntas_faceis = random.sample(selecionar_por_dificuldade(todas, "facil"), 6)
    perguntas_medias = random.sample(selecionar_por_dificuldade(todas, "medio"), 6)
    perguntas_dificeis = random.sample(selecionar_por_dificuldade(todas, "dificil"), 6)

    perguntas = perguntas_faceis + perguntas_medias + perguntas_dificeis

    pontuacao = 0
    pulos_restantes = 3
    usou_cartas = False
    indice_pergunta = 0
    respondidas = 0

    while respondidas < 15 and indice_pergunta < len(perguntas):
        pergunta_atual = perguntas[indice_pergunta]
        alternativas, correta = embaralhar_alternativas(pergunta_atual["alternativas"], pergunta_atual["correta"])
        mostrar_pergunta({"texto": pergunta_atual["texto"], "alternativas": alternativas}, respondidas + 1)

        print("\nDeseja usar alguma ajuda?")
        print(f"1 - Cartas | 2 - Pular ({pulos_restantes} disponíveis) | Enter - Responder")
        escolha = input("Opção: ").strip()

        if escolha == "2":
            pulou, pulos_restantes = usar_pulo(pulos_restantes)
            if pulou:
                print("Pergunta pulada. Vamos para a próxima.")
                indice_pergunta += 1
                continue

        elif escolha == "1":
            if not usou_cartas:
                alternativas, usou_cartas = usar_cartas(alternativas, correta, usou_cartas)
                mostrar_pergunta({"texto": pergunta_atual["texto"], "alternativas": alternativas}, respondidas + 1)
            else:
                print("Você já usou a ajuda das cartas.")

        resposta = analisa_resposta()

        if verificar_resposta(resposta, correta):
            premio = controle_pontuacao(respondidas + 1)
            pontuacao += premio
            respondidas += 1
            print(f"Certa resposta! Você acumulou R$ {pontuacao}.")
            if respondidas < 15:
                continuar_jogo(pontuacao)
        else:
            perda = controle_pontuacao(respondidas) // 2 if respondidas > 0 else 0
            print("Resposta errada! Você perdeu o jogo.")
            print(f"A resposta correta era: {correta})")
            print(f"Prêmio final: R$ {perda}.")
            return

        indice_pergunta += 1

    finalizar_jogo(pontuacao)

if __name__ == "__main__": #Só executa o jogo se esse arquivo for o principal
    iniciar_jogo()