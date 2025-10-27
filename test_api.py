"""
Script de teste para o endpoint /enviar
Execute: python test_api.py
"""

import requests
import json
import time

# URL da API
BASE_URL = "http://localhost:8000"

def test_enviar_mensagem():
    """Testa o envio de mensagens"""
    print("="*60)
    print("TESTANDO ENDPOINT /enviar")
    print("="*60)
    
    # Mensagens de teste
    mensagens = [
        {"nome": "João Silva", "texto": "Esta é a primeira mensagem de teste"},
        {"nome": "Maria Santos", "texto": "Segunda mensagem com RabbitMQ!"},
        {"nome": "Pedro Oliveira", "texto": "Testando o sistema de mensageria"},
    ]
    
    for i, msg in enumerate(mensagens, 1):
        print(f"\n[Teste {i}] Enviando mensagem...")
        print(f"Dados: {json.dumps(msg, indent=2)}")
        
        try:
            response = requests.post(
                f"{BASE_URL}/enviar",
                json=msg,
                timeout=10
            )
            
            if response.status_code == 200:
                print("✓ Mensagem enviada com sucesso!")
                print(f"Resposta: {json.dumps(response.json(), indent=2)}")
            else:
                print(f"✗ Erro: {response.status_code}")
                print(f"Detalhes: {response.text}")
                
        except requests.exceptions.ConnectionError:
            print("✗ Erro: Não foi possível conectar à API")
            print("Certifique-se de que o Docker Compose está rodando")
            return
        except Exception as e:
            print(f"✗ Erro inesperado: {e}")
        
        # Pequena pausa entre mensagens
        time.sleep(1)
    
    print("\n" + "="*60)
    print("Teste concluído!")
    print("="*60)
    print("\nPara ver as mensagens processadas, execute:")
    print("docker-compose logs -f consumer")

def test_health():
    """Testa o endpoint de health check"""
    print("\nTestando /health...")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        print(f"Status: {response.json()}")
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    print("\nVerificando se a API está rodando...")
    test_health()
    print()
    test_enviar_mensagem()

