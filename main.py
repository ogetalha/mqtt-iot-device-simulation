import paho.mqtt.client as mqtt
import time

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Successfully connected to broker.")
    else:
        print("Failed to connect to broker.")

def on_disconnect(client, userdata, rc):
    if rc == 0:
        print("Disconnected from broker.")
    else:
        print("Unexpected disconnection: Error")


client = mqtt.Client()
client.on_connect = on_connect
client.on_disconnect = on_disconnect

print("Attempting to connect...")

try:
    client.connect("test.mosquitto.org", 1883, 60)
    client.loop_start()
    time.sleep(2)
    client.disconnect()
    client.loop_stop()

except Exception as e:
    print(f"Error: {e}")