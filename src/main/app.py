from fastapi import FastAPI
from src.service.game_service import Game
from src.dto.game_dto import GameResponseDTO

app = FastAPI()


@app.get("/jogo/simular", response_model=GameResponseDTO)
def simular_jogo():
    game = Game(players={
        "jogador1": {"estilo": "impulsivo", "saldo": 300, "propriedades": [], "posicao": 0, "ativo": True},
        "jogador2": {"estilo": "exigente", "saldo": 300, "propriedades": [], "posicao": 0, "ativo": True},
        "jogador3": {"estilo": "cauteloso", "saldo": 300, "propriedades": [], "posicao": 0, "ativo": True},
        "jogador4": {"estilo": "aleatorio", "saldo": 300, "propriedades": [], "posicao": 0, "ativo": True}
    },
        boardgame={
        "donos": [None] * 20,
        "precos": [100, 120, 250, 120, 300, 350, 100, 170, 210, 200, 150, 150, 100, 200, 200, 170, 210, 150, 100, 200],
        "alugueis": [10, 15, 55, 20, 30, 50, 10, 17, 21, 20, 15, 65, 10, 60, 20, 17, 21, 15, 70, 20]
    })
    winner, players = game.play()

    return {"vencedor": winner, "jogadores": players}
