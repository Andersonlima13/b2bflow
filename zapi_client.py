import requests
from dotenv import load_dotenv
import os

load_dotenv()

INSTANCE = os.getenv("ZAPI_INSTANCE")
TOKEN = os.getenv("ZAPI_TOKEN")


def enviar_mensagem(telefone, mensagem):

    url = (
        f"https://api.z-api.io/"
        f"instances/{INSTANCE}/token/{TOKEN}/send-text"
    )

    payload = {
        "phone": telefone,
        "message": mensagem
    }

    response = requests.post(
        url,
        json=payload
    )

    return response.json()