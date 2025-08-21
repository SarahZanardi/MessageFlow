# WhatsApp Disparo - Python

Projeto para envio automatizado de mensagens via **WhatsApp Cloud API** usando Python.  
Permite envio individual, em massa e integração com webhook para receber mensagens e status.

---

## 🚀 Pré-requisitos
- Python 3.10+
- Conta configurada no [WhatsApp Cloud API](https://developers.facebook.com/docs/whatsapp/cloud-api)
- Token de acesso (`WHATSAPP_TOKEN`) e `PHONE_NUMBER_ID`
- Navegador ou terminal para executar os scripts

---

## ⚙️ Instalação
1. Faça o download do projeto (`whatsapp-disparo.zip`) e extraia.
2. Entre na pasta do projeto:

```bash
cd whatsapp-disparo
(Opcional) Crie um ambiente virtual:

bash
Copiar
Editar
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
Instale as dependências:

bash
Copiar
Editar
pip install -r requirements.txt
🔑 Configuração
Edite o arquivo .env e preencha com suas credenciais:

env
Copiar
Editar
GRAPH_VERSION=v21.0
PHONE_NUMBER_ID=SEU_PHONE_NUMBER_ID
WABA_ID=SEU_WABA_ID
WHATSAPP_TOKEN=SEU_TOKEN_LONGO_PRAZO
VERIFY_TOKEN=MEU_TOKEN_VERIFICACAO
💬 Uso
1. Enviar mensagem individual
No arquivo client.py, defina o número de teste:

python
Copiar
Editar
numero = "55DDXXXXXXXXX"
Execute:

bash
Copiar
Editar
python client.py
2. Enviar mensagens em massa
Edite contatos.csv com os contatos:

Copiar
Editar
phone,nome
5511999999999,Ana
5531998887777,Caio
Personalize a mensagem em send_batch.py:

python
Copiar
Editar
MENSAGEM = "Olá {nome}, tudo bem? Temos novidades para você!"
Execute:

bash
Copiar
Editar
python send_batch.py
3. Receber mensagens (Webhook)
Execute o servidor FastAPI:

bash
Copiar
Editar
uvicorn webhook:app --reload --port 8000
Configure o webhook no WhatsApp Cloud API com a URL:

arduino
Copiar
Editar
http://SEU_SERVIDOR:8000/webhook
As mensagens recebidas aparecerão no terminal em formato JSON.

✨ Funcionalidades
Envio de mensagens de texto individuais

Envio em massa via CSV

Envio de imagens por link

Envio de mensagens via template aprovado

Webhook para receber mensagens e status (sent, delivered, read, failed)

📌 Boas práticas
Sempre teste primeiro com poucos contatos.

Evite envio de spam ou mensagens sem opt-in.

Utilize o .env para manter tokens seguros.

Para mensagens fora da janela de 24h, use templates aprovados.

Monitore entregas e falhas via webhook.

