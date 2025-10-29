import json
import paho.mqtt.client as mqtt
from typing import Dict, Any

MQTT_BROKER = 'localhost'
MQTT_PORT = 1883
MQTT_TOPIC = "devices/pump"

client = mqtt.Client()

def connect() -> None:
    # client.username_pw_set('pump_simulator', 'test123')
    client.connect(MQTT_BROKER, MQTT_PORT)
    client.loop_start()

def disconnect() -> None:
    client.loop_stop()
    client.disconnect()

def send(status_dict: Dict[str, Any]) -> None:
    for key, value in status_dict.items():
        topic = f"{MQTT_TOPIC}/{key}"
        client.publish(topic, str(value))