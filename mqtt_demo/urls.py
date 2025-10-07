from django.urls import path
from .views import mqtt_publish_get

urlpatterns = [
    path('publish-get/', mqtt_publish_get, name='mqtt-publish-get'),
]