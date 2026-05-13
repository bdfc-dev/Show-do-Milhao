FASES = {
    1: {"perguntas": 3, "dificuldade": "fácil", "premio": 100},
    2: {"perguntas": 3, "dificuldade": "médio", "premio": 500},
    3: {"perguntas": 4, "dificuldade": "difícil", "premio": 1000},
}

# Estado do jogo
jogador = {
    "fase_atual": 1,
    "perguntas_certas": 0,
    "premio_total": 0,
    "usou_cartas": False,
    "usou_pulo": False,
}