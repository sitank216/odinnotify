import os
import requests
from bs4 import BeautifulSoup
from flask import Flask, jsonify
from dotenv import load_dotenv

# Carrega o arquivo .env
load_dotenv()

# Flask setup
app = Flask(__name__)

# URL do Vikingz Odin na loja do StreamElements
URL = "https://streamelements.com/vikingz_odin/store"
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")

# Obtém a porta automaticamente do Render
PORT = int(os.getenv("PORT", 5000))

# Função que verifica novos itens e envia alertas no Discord
def verificar_novos_itens():
    try:
        response = requests.get(URL)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # Ajuste conforme a estrutura real da loja
        itens = soup.find_all('div', class_='item-class')

        for item in itens:
            nome_item = item.text.strip()
            mensagem = f'Novo item adicionado na loja: {nome_item}'

            # Envia mensagem no Discord
            response_discord = requests.post(DISCORD_WEBHOOK_URL, json={"content": mensagem})
            
            if response_discord.status_code == 200:
                print(f'Alerta enviado ao Discord: {nome_item}')
            else:
                print(f'Erro ao enviar alerta ao Discord: {response_discord.status_code}')

    except requests.RequestException as erro:
        print(f"Erro ao acessar o site: {erro}")

# Rota Flask para confirmar o status do servidor
@app.route('/')
def home():
    return jsonify({"status": f"Servidor rodando na porta {PORT}"})

if __name__ == "__main__":
    print(f"Servidor Flask rodando em http://127.0.0.1:{PORT}")
    app.run(host="0.0.0.0", port=PORT)
