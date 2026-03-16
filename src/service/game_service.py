import random

# players = {
#     "jogador1": {"estilo": "impulsivo", "saldo": 300, "propriedades": [], "posicao": 0, "ativo": True},
#     "jogador2": {"estilo": "exigente", "saldo": 300, "propriedades": [], "posicao": 0, "ativo": True},
#     "jogador3": {"estilo": "cauteloso", "saldo": 300, "propriedades": [], "posicao": 0, "ativo": True},
#     "jogador4": {"estilo": "aletorio", "saldo": 300, "propriedades": [], "posicao": 0, "ativo": True}
# }

# boardgame = {
#     "donos": [None] * 20,
#     "precos": [100, 120, 250, 120, 300, 350, 100, 170, 210, 200, 150, 150, 100, 200, 200, 170, 210, 150, 100, 200],
#     "alugueis": [10, 15, 55, 20, 30, 50, 10, 17, 21, 20, 15, 65, 10, 60, 20, 17, 21, 15, 70, 20]
# }


class Game:
    def __init__(self, players, boardgame):
        self.players = players
        self.boardgame = boardgame
        self.turnos = 0

    def __dice(self):
        return random.randint(0, 5)

    def play(self):
        for t in range(1000):
            self.turnos += 1
            # print(self.turnos)

            for p_nome in self.players:
                player = self.players[p_nome]

                if not player["ativo"]:
                    continue

                dice_number = self.__dice()
                player["posicao"] += dice_number

                if player["posicao"] >= 20:
                    player["posicao"] %= 20
                    player["saldo"] += 100

                pos = player["posicao"]
                # print(pos)
                current_owner = self.boardgame["donos"][pos]
                preco = self.boardgame["precos"][pos]
                aluguel = self.boardgame["alugueis"][pos]

                if current_owner is None:
                    buy = False
                    if player["estilo"] == "impulsivo" and player["saldo"] >= preco:
                        buy = True
                    elif player["estilo"] == "exigente" and player["saldo"] >= preco and aluguel > 50:
                        buy = True
                    elif player["estilo"] == "cauteloso" and (player["saldo"] - preco) >= 80:
                        buy = True
                    elif player["estilo"] == "aleatorio" and player["saldo"] >= preco:
                        if random.random() < 0.5:
                            buy = True

                    if buy:
                        player["saldo"] -= preco
                        player["propriedades"].append(pos)
                        self.boardgame["donos"][pos] = p_nome
                        # print(self.boardgame["donos"])

                elif current_owner != p_nome:
                    player["saldo"] -= aluguel
                    self.players[current_owner]["saldo"] += aluguel

                if player["saldo"] < 0:
                    player["ativo"] = False

                    for i in range(20):
                        if self.boardgame["donos"][i] == p_nome:
                            self.boardgame["donos"][i] = None

                ativos = [n for n in self.players if self.players[n]["ativo"]]
                if len(ativos) == 1:
                    vencedor_id = ativos[0]
                    jogadores_ordenados = sorted(
                        self.players,
                        key=lambda n: self.players[n]["saldo"],
                        reverse=True,
                    )
                    return (
                        self.players[vencedor_id]["estilo"],
                        [self.players[n]["estilo"]
                            for n in jogadores_ordenados],
                    )

        vencedor = max([n for n in self.players if self.players[n]["ativo"]],
                       key=lambda n: self.players[n]["saldo"])
        jogadores_ordenados = sorted(
            self.players,
            key=lambda n: self.players[n]["saldo"],
            reverse=True,
        )

        return (
            self.players[vencedor]["estilo"],
            [self.players[n]["estilo"] for n in jogadores_ordenados],
        )

# if __name__ == "__main__":
#     game = Game(players=players,
#                 boardgame=boardgame)

#     winner, players = game.play()
#     print(winner, players)
#     print(players[0]["saldo"])
