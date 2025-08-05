import redis  # Importa a biblioteca Redis para conectar e interagir com o servidor Redis
import os  # Importa a biblioteca os para acessar variáveis de ambiente do sistema

# Cria um cliente Redis conectando ao host definido na variável de ambiente REDIS_HOST ou 'localhost' por padrão
# Usa a porta 6379 e define decode_responses=True para que as respostas sejam strings em vez de bytes
redis_client = redis.Redis(host=os.getenv('REDIS_HOST', 'localhost'), port=6379, decode_responses=True)

# Define o nome do canal que será escutado
channel = 'pub-sub-channel'

# Cria um objeto pubsub para escutar mensagens publicadas no Redis
# A opção ignore_subscribe_messages=True ignora mensagens de controle como 'subscribe' ou 'unsubscribe'
pubsub = redis_client.pubsub(ignore_subscribe_messages=True)

# Inscreve o cliente no canal especificado para começar a receber mensagens publicadas nele
pubsub.subscribe(channel)

# Loop que escuta continuamente por novas mensagens no canal
for message in pubsub.listen():
    # Imprime o conteúdo da mensagem recebida
    print(f"Mensagem recebida no canal '{channel}': {message['data']}")