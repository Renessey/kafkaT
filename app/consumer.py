import pika
import json
import logging

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Configuração do RabbitMQ
RABBITMQ_HOST = "rabbitmq"
RABBITMQ_USER = "admin"
RABBITMQ_PASS = "admin123"
QUEUE_NAME = "mensagens"

def main():
    """Função principal do consumidor"""
    logger.info("Iniciando consumidor RabbitMQ...")
    
    try:
        # Conectar ao RabbitMQ
        credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
        parameters = pika.ConnectionParameters(
            host=RABBITMQ_HOST,
            credentials=credentials
        )
        connection = pika.BlockingConnection(parameters)
        channel = connection.channel()
        
        # Declarar a fila
        channel.queue_declare(queue=QUEUE_NAME, durable=True)
        
        logger.info(f"Esperando mensagens da fila '{QUEUE_NAME}'...")
        print("\n" + "="*60)
        print("CONSUMIDOR RABBITMQ ATIVO")
        print("="*60)
        print("\nAguardando mensagens...\n")
        
        def callback(ch, method, properties, body):
            """Função chamada quando uma mensagem é recebida"""
            try:
                # Decodificar a mensagem
                mensagem_data = json.loads(body.decode('utf-8'))
                
                logger.info(f"Mensagem recebida da fila '{QUEUE_NAME}'")
                
                # Exibir a mensagem no terminal
                print("\n" + "-"*60)
                print("NOVA MENSAGEM RECEBIDA:")
                print("-"*60)
                print(f"De: {mensagem_data.get('nome', 'Anônimo')}")
                print(f"Texto: {mensagem_data.get('texto', 'Sem texto')}")
                print("-"*60 + "\n")
                
                # Confirmar o processamento
                ch.basic_ack(delivery_tag=method.delivery_tag)
                
            except Exception as e:
                logger.error(f"Erro ao processar mensagem: {e}")
                ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)
        
        # Configurar o consumidor
        channel.basic_qos(prefetch_count=1)
        channel.basic_consume(
            queue=QUEUE_NAME,
            on_message_callback=callback
        )
        
        # Começar a consumir mensagens
        channel.start_consuming()
        
    except KeyboardInterrupt:
        logger.info("Interrompendo consumidor...")
        channel.stop_consuming()
    except Exception as e:
        logger.error(f"Erro no consumidor: {e}")
    finally:
        if 'connection' in locals() and connection.is_open:
            connection.close()
        logger.info("Consumidor encerrado")

if __name__ == "__main__":
    main()

