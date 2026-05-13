from classes import *
import random



def atualizar_premio():
    fase = jogador["fase_atual"]
    jogador["premio_total"] += FASES[fase]["premio"]









def finalizar_jogo():
    print(f"\nFim de jogo! Você acumulou R$ {jogador['premio_total']} em prêmios.")
    exit()

























def simular_jogo():
    for fase in range(1, len(FASES)+1):
        jogador["fase_atual"] = fase
        dados_fase = FASES[fase]
        print(f"\n--- Fase {fase} | Dificuldade: {dados_fase['dificuldade']} ---")
        for i in range(dados_fase["perguntas"]):
            print(f"Pergunta {i+1} da fase {fase}")
            acerto = random.choice([True, False])  # Simulando se o jogador acerta
            if acerto:
                jogador["perguntas_certas"] += 1
                atualizar_premio()
                print("Resposta correta!")
            else:
                print("Resposta errada.")
                finalizar_jogo()
    finalizar_jogo()