from django.apps import AppConfig
from .mqtt_client import start_mqtt


class MqttDemoConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'mqtt_demo'

    def ready(self):
        start_mqtt()
