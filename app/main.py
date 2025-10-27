from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pika
import json
import logging

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Sistema de Mensageria com RabbitMQ")

# Configuração do RabbitMQ
RABBITMQ_HOST = "rabbitmq"
RABBITMQ_USER = "admin"
RABBITMQ_PASS = "admin123"
QUEUE_NAME = "mensagens"

def get_rabbitmq_connection():
    """Cria e retorna uma conexão com RabbitMQ"""
    try:
        credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
        parameters = pika.ConnectionParameters(
            host=RABBITMQ_HOST,
            credentials=credentials
        )
        connection = pika.BlockingConnection(parameters)
        return connection
    except Exception as e:
        logger.error(f"Erro ao conectar ao RabbitMQ: {e}")
        return None

class Mensagem(BaseModel):
    nome: str
    texto: str

@app.get("/")
def read_root():
    return {
        "message": "Sistema de Mensageria com RabbitMQ",
        "endpoints": {
            "/enviar": "POST - Envia mensagem para o RabbitMQ",
            "/docs": "Documentação da API",
            "/health": "Health check"
        }
    }

@app.post("/enviar")
def enviar_mensagem(mensagem: Mensagem):
    """
    Endpoint para enviar mensagens para o RabbitMQ
    
    Recebe um JSON com nome e texto, e envia para a fila RabbitMQ
    """
    connection = get_rabbitmq_connection()
    
    if not connection:
        raise HTTPException(
            status_code=503,
            detail="Serviço RabbitMQ não está disponível"
        )
    
    try:
        # Criar canal
        channel = connection.channel()
        
        # Declarar a fila
        channel.queue_declare(queue=QUEUE_NAME, durable=True)
        
        # Criar a mensagem
        mensagem_data = {
            "nome": mensagem.nome,
            "texto": mensagem.texto
        }
        
        # Enviar para a fila
        channel.basic_publish(
            exchange='',
            routing_key=QUEUE_NAME,
            body=json.dumps(mensagem_data),
            properties=pika.BasicProperties(
                delivery_mode=2,  # Torna a mensagem persistente
            )
        )
        
        logger.info(f"Mensagem enviada com sucesso: {mensagem_data}")
        
        # Fechar conexão
        connection.close()
        
        return {
            "status": "sucesso",
            "mensagem": "Mensagem enviada para o RabbitMQ",
            "dados": mensagem_data,
            "fila": QUEUE_NAME
        }
        
    except Exception as e:
        logger.error(f"Erro ao enviar mensagem: {e}")
        if connection:
            connection.close()
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao enviar mensagem para o RabbitMQ: {str(e)}"
        )

@app.get("/health")
def health_check():
    """Endpoint de health check"""
    connection = get_rabbitmq_connection()
    rabbitmq_status = "disponível" if connection else "indisponível"
    if connection:
        connection.close()
    return {
        "status": "ok",
        "rabbitmq": rabbitmq_status
    }

