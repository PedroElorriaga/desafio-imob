from pydantic import BaseModel


class GameResponseDTO(BaseModel):
    vencedor: str
    jogadores: list[str]
