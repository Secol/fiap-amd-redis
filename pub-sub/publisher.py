import redis  # Importa a biblioteca Redis para comunicação com o servidor Redis
from datetime import datetime  # Importa a classe datetime para capturar data e hora atuais
import time  # Importa a biblioteca time para trabalhar com intervalos de tempo
import os  # Importa a biblioteca os para acessar variáveis de ambiente do sistema

# Cria um cliente Redis conectando ao host definido na variável de ambiente REDIS_HOST ou 'localhost' por padrão
# Usa a porta 6379 (padrão do Redis) e define decode_responses=True para retornar strings em vez de bytes
redis_client = redis.Redis(host=os.getenv('REDIS_HOST', 'localhost'), port=6379, decode_responses=True)

# Define o nome do canal onde as mensagens serão publicadas
channel = 'pub-sub-channel'

# Loop infinito que publica mensagens no canal a cada 5 segundos
while True:
    # Captura a data e hora atuais
    now = datetime.now()
    
    # Cria uma string com uma saudação e a hora atual formatada
    payload = f"Olá mundo, agora são {now.hour}:{now.minute}:{now.second} do dia {now.day}/{now.month}/{now.year}"
    
    # Publica a mensagem no canal definido
    redis_client.publish(channel, payload)
    
    # Exibe no terminal a mensagem que foi publicada
    print(f"Mensagem publicada no canal '{channel}': {payload}")
    
    # Aguarda 5 segundos antes de publicar a próxima mensagem
    time.sleep(5)