import redis  # Importa a biblioteca Redis para interagir com o servidor Redis
import uuid  # Importa a biblioteca uuid para gerar identificadores únicos
import time  # Importa a biblioteca time para controle de tempo (pausas)
import os  # Importa a biblioteca os para acessar variáveis de ambiente do sistema

# Cria um cliente Redis conectando-se ao host especificado ou ao 'localhost' por padrão
# decode_responses=True garante que as respostas serão strings em vez de bytes
redis_client = redis.Redis(host=os.getenv('REDIS_HOST', 'localhost'), port=6379, decode_responses=True)

# Nome do grupo de consumidores que será usado para processar o stream
group_name = 'order-processing-group'

# Nome do stream (canal) no Redis de onde os eventos serão lidos
channel = 'order-stream-channel'

# Gera um identificador único para o consumidor atual (parte de um Consumer Group)
consumer = f'consumer-{str(uuid.uuid4())[:8]}'  # Ex: consumer-1a2b3c4d

# Tenta criar o grupo de consumidores no stream. Se já existir, trata o erro
try:
    redis_client.xgroup_create(channel, group_name, id="0", mkstream=True)
    # id="0" indica que o grupo começará a ler desde o início do stream
    # mkstream=True cria o stream caso ele ainda não exista
    print("Grupo criado.")
except redis.ResponseError as ex:
    # Se o grupo já existe, apenas segue em frente
    if "BUSYGROUP" in str(ex):
        print("Grupo já existe, seguindo…")
    else:
        # Se for outro tipo de erro, relança a exceção
        raise

# Informa no terminal que o consumidor está pronto para ler do stream
print(f"Consumidor {consumer} lendo de '{channel}' no grupo '{group_name}'")

# Loop infinito para leitura contínua dos eventos do stream
while True:
    # Lê até 5 mensagens do stream, bloqueando por até 5 segundos se não houver nenhuma disponível
    resp = redis_client.xreadgroup(group_name, consumer, {channel: ">"}, count=5, block=5000)
    
    # Se não houver mensagens novas, recomeça o loop
    if not resp:
        continue

    # Itera sobre as mensagens retornadas (msgs é uma lista de tuplas com ID e dados)
    for _, msgs in resp:
        for msg_id, data in msgs:
            # Exibe o ID da mensagem e seu conteúdo
            print(f"{msg_id}\t{data}")
            # Confirma (acknowledge) que a mensagem foi processada com sucesso pelo consumidor
            redis_client.xack(channel, group_name, msg_id)

    # Aguarda 1 segundo antes de tentar ler novas mensagens novamente
    time.sleep(1)