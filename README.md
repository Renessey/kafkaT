# Sistema de Mensageria com RabbitMQ e FastAPI

Sistema distribuído que demonstra o uso de RabbitMQ para mensageria assíncrona com FastAPI.

## Arquitetura

- **FastAPI**: API REST para receber mensagens (porta 8000)
- **RabbitMQ**: Sistema de mensageria (porta 5672)
- **Consumer**: Processador de mensagens em background

## Como Usar

### 1. Iniciar o sistema

```bash
docker-compose up -d
```

Isso iniciará:
- RabbitMQ (porta 5672 para AMQP, 15672 para interface web)
- FastAPI (porta 8000)
- Consumer (executando em background)

### 2. Enviar uma mensagem

Faça uma requisição POST para o endpoint `/enviar`:

**Via curl:**
```bash
curl -X POST "http://localhost:8000/enviar" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João",
    "texto": "Esta é uma mensagem de teste"
  }'
```

**Via Python:**
```python
import requests

mensagem = {
    "nome": "Maria",
    "texto": "Olá do FastAPI!"
}

response = requests.post("http://localhost:8000/enviar", json=mensagem)
print(response.json())
```

### 3. Ver a mensagem sendo processada

As mensagens processadas pelo consumer aparecerão no terminal:
```bash
docker-compose logs -f consumer
```

### 4. Interface Web do RabbitMQ

Acesse a interface de gerenciamento do RabbitMQ:
- URL: http://localhost:15672
- Usuário: `admin`
- Senha: `admin123`

### 5. Documentação da API

Acesse: http://localhost:8000/docs

## Endpoints

- `GET /` - Página inicial com informações
- `POST /enviar` - Envia uma mensagem para o RabbitMQ
- `GET /health` - Health check do sistema

## Estrutura do Projeto

```
.
├── docker-compose.yml       # Orquestração dos serviços
├── Dockerfile               # Imagem do FastAPI
├── Dockerfile.consumer      # Imagem do Consumer
├── requirements.txt         # Dependências Python
├── README.md               # Este arquivo
└── app/
    ├── main.py             # Aplicação FastAPI
    └── consumer.py         # Consumidor RabbitMQ
```

## Parar o sistema

```bash
docker-compose down
```

## Requisitos

- Docker
- Docker Compose

## Exemplo de Resposta

Quando você enviar uma mensagem, receberá uma resposta como:

```json
{
  "status": "sucesso",
  "mensagem": "Mensagem enviada para o RabbitMQ",
  "dados": {
    "nome": "João",
    "texto": "Esta é uma mensagem de teste"
  },
  "fila": "mensagens"
}
```

E no terminal do consumer verá:

```
------------------------------------------------------------
NOVA MENSAGEM RECEBIDA:
------------------------------------------------------------
De: João
Texto: Esta é uma mensagem de teste
------------------------------------------------------------
```

