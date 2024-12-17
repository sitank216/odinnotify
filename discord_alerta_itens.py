import os
import requests
from bs4 import BeautifulSoup
from flask import Flask, jsonify

# Flask setup
app = Flask(__name__)

# URL do Vikingz Odin na loja do StreamElements
URL = "https://streamelements.com/vikingz_odin/store"
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1296207878264193074/khq9hFetEBPLS8hqC5YU-SqjOLdzOvHTvEwM1uOx1ELs68YkmSb6LzOlJ1-d6xQ3JuvZ"

# Obtém a porta automaticamente do Render
PORT = int(os.getenv("PORT", 5000))

# Função que verifica novos itens e envia alertas no Discord
def verificar_novos_itens():
    try:
        response = requests.get(URL)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        itens = soup.find_all('div', class_='item-class')  # Ajuste conforme a estrutura real da loja.

        for item in itens:
            nome_item = item.text.strip()
            mensagem = f'Novo item adicionado na loja: {nome_item}'

            # Envia mensagem no Discord
            requests.post('https://discord.com/api/webhooks/1296207878264193074/khq9hFetEBPLS8hqC5YU-SqjOLdzOvHTvEwM1uOx1ELs68YkmSb6LzOlJ1-d6xQ3JuvZ', json={"content": mensagem})
            print(f'Alerta enviado ao Discord: {nome_item}')

    except requests.RequestException as erro:
        print(f"Erro ao acessar o site: {erro}")

# Rota Flask para confirmar o status do servidor
@app.route('/')
def home():
    return jsonify({"status": "Servidor ativo e monitorando a loja!"})

# Executa o Flask no Render
if __name__ == "__main__":
    PORT = 5000  # Garante a porta correta
    print(f"Servidor rodando em http://127.0.0.1:{PORT}")
    app.run(host="127.0.0.1", port=PORT)