import os
import time
import random
import requests
from typing import Dict, List, Optional
from dotenv import load_dotenv

load_dotenv()

GRAPH_VERSION = os.getenv("GRAPH_VERSION", "v21.0")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
TOKEN = os.getenv("WHATSAPP_TOKEN")

BASE_URL = f"https://graph.facebook.com/{GRAPH_VERSION}/{PHONE_NUMBER_ID}/messages"
HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

class WhatsAppClient:
    def __init__(self, base_url: str = BASE_URL, headers: Dict = HEADERS):
        self.base_url = base_url
        self.headers = headers

    def _post(self, payload: Dict) -> Dict:
        resp = requests.post(self.base_url, headers=self.headers, json=payload, timeout=30)
        try:
            data = resp.json()
        except Exception:
            data = {"error": f"Non-JSON response: {resp.text}"}
        if resp.status_code >= 400:
            raise RuntimeError(f"API error {resp.status_code}: {data}")
        return data

    def send_text(self, to: str, body: str) -> Dict:
        payload = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "text",
            "text": {"preview_url": False, "body": body}
        }
        return self._post(payload)

    def send_image_by_link(self, to: str, link: str, caption: Optional[str] = None) -> Dict:
        payload = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "image",
            "image": {"link": link, **({"caption": caption} if caption else {})}
        }
        return self._post(payload)

    def send_template(self, to: str, template_name: str, lang: str = "pt_BR",
                      components: Optional[List[Dict]] = None) -> Dict:
        payload = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "template",
            "template": {
                "name": template_name,
                "language": {"code": lang},
                **({"components": components} if components else {})
            }
        }
        return self._post(payload)

if __name__ == "__main__":
    client = WhatsAppClient()
    numero = "55DDXXXXXXXXX"
    print(client.send_text(numero, "Olá! Mensagem via WhatsApp Cloud API 🚀"))
