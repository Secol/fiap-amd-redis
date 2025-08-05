import redis  # Importa a biblioteca Redis para comunicação com o servidor Redis
import uuid  # Importa a biblioteca uuid para gerar identificadores únicos (UUIDs)
import time  # Importa a biblioteca time para trabalhar com pausas temporais
from datetime import datetime  # Importa a classe datetime para obter data e hora atuais
import os  # Importa a biblioteca os para acessar variáveis de ambiente do sistema

# Cria um cliente Redis, conectando ao host definido na variável de ambiente REDIS_HOST ou 'localhost' por padrão
# Usa a porta padrão 6379 e decode_responses=True para retornar strings em vez de bytes
redis_client = redis.Redis(host=os.getenv('REDIS_HOST', 'localhost'), port=6379, decode_responses=True)

# Define o nome do stream (canal) Redis onde os eventos serão publicados
channel = 'order-stream-channel'

# Loop infinito que publica eventos a cada 5 segundos
while True:
    # Cria um dicionário representando um evento de criação de pedido
    event_payload = {
        'event_type': 'OrderCreated',  # Tipo do evento
        'order_id': str(uuid.uuid4()),  # ID único do pedido gerado com UUID
        'status': 'created',  # Status inicial do pedido
        'timestamp': datetime.now().isoformat()  # Timestamp do momento do evento, em formato ISO 8601
    }

    # Publica o evento no stream Redis usando o comando XADD
    redis_client.xadd(channel, event_payload)

    # Exibe no terminal o evento que foi publicado
    print(f"Evento publicado no canal {channel}: {event_payload}")

    # Aguarda 5 segundos antes de publicar o próximo evento
    time.sleep(5)