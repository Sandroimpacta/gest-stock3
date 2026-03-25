# from twilio.rest import Client
# from src.Infrastructure.ExternalServices.twilio_service import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE

# class TwilioService:

#     def __init__(self):
#         self.client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

#     def send_whatsapp(self, phone, message):
#         # garante que o número está no formato internacional
#         if not phone.startswith("+"):
#             raise ValueError("Número deve estar no formato internacional: +5511999999999")
        
#         try:
#             msg = self.client.messages.create(
#                 body=message,
#                 from_=f"whatsapp:{TWILIO_PHONE}",
#                 to=f"whatsapp:{phone}"
#             )
#             return msg.sid
#         except Exception as e:
#             print(f"[TwilioService] Erro ao enviar WhatsApp: {e}")
#             return None






import os
from twilio.rest import Client

class TwilioService:

    def __init__(self):
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        self.twilio_phone = os.getenv("TWILIO_PHONE")

        if not all([self.account_sid, self.auth_token, self.twilio_phone]):
            raise ValueError("Variáveis de ambiente do Twilio não configuradas corretamente")

        self.client = Client(self.account_sid, self.auth_token)

    def send_whatsapp(self, phone, message):
        # garante que o número está no formato internacional
        if not phone.startswith("+"):
            raise ValueError("Número deve estar no formato internacional: +5511999999999")
        
        try:
            msg = self.client.messages.create(
                body=message,
                from_=f"whatsapp:{self.twilio_phone}",
                to=f"whatsapp:{phone}"
            )
            return msg.sid
        except Exception as e:
            print(f"[TwilioService] Erro ao enviar WhatsApp: {e}")
            return None