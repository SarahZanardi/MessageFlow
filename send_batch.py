import pandas as pd
import time, random
from client import WhatsAppClient

CSV_PATH = "contatos.csv"
MENSAGEM = "Olá {nome}, tudo bem? Passando para avisar que {oferta}."

def main():
    df = pd.read_csv(CSV_PATH, dtype=str).drop_duplicates(subset=["phone"]).dropna(subset=["phone"])
    client = WhatsAppClient()

    for i, row in df.iterrows():
        phone = row["phone"].strip()
        nome = row.get("nome", "").strip() or "cliente"
        corpo = MENSAGEM.format(nome=nome, oferta="temos novidades para você 🚀")

        try:
            resp = client.send_text(phone, corpo)
            print(i, phone, "OK", resp.get("messages", [{}])[0].get("id"))
        except Exception as e:
            print(i, phone, "ERRO", e)

        time.sleep(random.uniform(0.8, 1.8))

if __name__ == "__main__":
    main()
