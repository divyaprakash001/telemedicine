import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from users.models import CustomUser
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


class DoctorStatusConsumer(AsyncWebsocketConsumer):
    async def connect(self):
      self.doctor_id = self.scope['url_route']['kwargs']['doctor_id']
      await self.channel_layer.group_add(f"doctor_{self.doctor_id}", self.channel_name)
      await self.accept()

      logger.info(f"WebSocket connected for Doctor ID {self.doctor_id}")

    async def disconnect(self, close_code):
      await self.channel_layer.group_discard(f"doctor_{self.doctor_id}", self.channel_name)
      logger.info(f"WebSocket disconnected for Doctor ID {self.doctor_id} (code: {close_code})")

    async def receive(self, text_data):
      logger.info(f"Received WebSocket data for Doctor {self.doctor_id}: {text_data}")
      data = json.loads(text_data)
      status = data.get("status")

      if status in ["online", "offline"]:
        is_online = True if status == "online" else False

        # update doctor status in DB only when doctor sends status
        await sync_to_async(lambda: CustomUser.objects.filter(id=self.doctor_id).update(is_online=is_online))()
        
        logger.info(f"Doctor {self.doctor_id} status updated to {status.upper()}")
        #  notify all patients subscribed to this doctor
        await self.channel_layer.group_send(
            f"doctor_{self.doctor_id}",
            {"type": "send_status", "status": status}
        )

    async def send_status(self, event):
      await self.send(text_data=json.dumps({"status": event["status"]}))
