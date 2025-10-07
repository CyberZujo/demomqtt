import paho.mqtt.client as mqtt
import threading

def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT broker")
    client.subscribe("devices/+/status")

def on_message(client, userdata, msg):
    print(f"Topic: {msg.topic}, Message: {msg.payload.decode()}")

def start_mqtt():
    print("MQTT STARTING")
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect("broker.hivemq.com", 1883, 60)
    thread = threading.Thread(target=client.loop_forever)
    thread.daemon = True
    thread.start()
