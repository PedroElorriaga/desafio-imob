# Desafio Imobiliario - API de Simulacao

API HTTP para simular um jogo de compra e aluguel de propriedades entre 4 jogadores com estrategias diferentes.

## Tecnologias

- Python 3.11
- FastAPI
- Uvicorn
- Pipenv

## Estrutura do projeto

```text
.
|-- Pipfile
|-- src
|   |-- main
|   |   -- app.py
|   |-- service
|   |    -- game_service.py
|   |-- dto
|   |   -- game_dto.py
-- README.md
```

## Requisitos

- Python 3.11 instalado
- Pipenv instalado

Instalar Pipenv (se necessario):

```bash
pip install pipenv
```

## Instalacao

Na raiz do projeto, instale as dependencias:

```bash
pipenv install
```

## Como executar

Subir a API com o script do Pipfile:

```bash
pipenv run start
```

A API sera iniciada em:

- http://localhost:8080

## Endpoint principal

### Simular jogo

- Metodo: `GET`
- URL: `http://localhost:8080/jogo/simular`

Exemplo de chamada:

```bash
curl http://localhost:8080/jogo/simular
```

Exemplo de resposta:

```json
{
  "vencedor": "cauteloso",
  "jogadores": ["cauteloso", "aleatorio", "exigente", "impulsivo"]
}
```

## Contrato de resposta

- `vencedor`: string com o estilo do jogador vencedor
- `jogadores`: lista de strings com estilos dos jogadores ordenados por saldo (maior para menor)

## Regras resumidas da simulacao

- Cada jogador inicia com saldo 300
- O tabuleiro tem 20 posicoes
- Ao completar uma volta no tabuleiro, ganha 100 de saldo
- Jogadores podem comprar propriedades conforme seu estilo
- Se cair em propriedade de outro jogador, paga aluguel
- Jogador com saldo negativo fica inativo
- O jogo termina quando sobra 1 jogador ativo ou ao atingir 1000 turnos

## Documentacao automatica

Com a API rodando, voce pode acessar:

- Swagger UI: http://localhost:8080/docs

## Ajuda da IA

Onde utilizei IA para me ajudar

- README.MD (Para agilizar e facilitar a criação da documentação)
- Ordenar os players vencedores (Tive um pouco de dificuldade de ordenar os players por saldo)