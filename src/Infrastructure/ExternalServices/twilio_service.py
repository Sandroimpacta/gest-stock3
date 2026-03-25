# # 📄 src/Infrastructure/ExternalServices/twilio_service.py

import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

class TwilioService:
    def __init__(self):
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        self.phone = os.getenv("TWILIO_PHONE")

        print("SID:", self.account_sid)
        print("TOKEN:", self.auth_token)


        if not all([self.account_sid, self.auth_token, self.phone]):
            raise EnvironmentError(
                "[TwilioService] Verifique o .env: TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN e TWILIO_PHONE precisam estar definidos"
            )

        # Apenas cria o cliente, sem testar fetch()
        self.client = Client(self.account_sid, self.auth_token)
        print(f"[TwilioService] Cliente Twilio inicializado com sucesso")

    def send_whatsapp(self, phone: str, message: str):
        if not phone.startswith("+"):
            raise ValueError(
                "[TwilioService] Número deve estar no formato internacional: +5511999999999"
            )

        try:
            msg = self.client.messages.create(
                body=message,
                from_=f"whatsapp:{self.phone}",
                to=f"whatsapp:{phone}"
            )
            print(f"[TwilioService] Mensagem enviada com SID: {msg.sid}")
            return msg.sid

        except Exception as e:
            print(f"[TwilioService] Erro ao enviar WhatsApp: {e}")
            return None







