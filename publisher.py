import paho.mqtt.client as mqtt
import time
import random

broker_adresi = "localhost"
port = 1883

# GÜNCELLEME: Paho-MQTT v2.0 uyumluluğu için sürüm belirtildi
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "AkilliEv_Sensoru")
client.connect(broker_adresi, port)

print("Sensör verileri gönderilmeye başlandı... (Durdurmak için CTRL+C)")

try:
    while True:
        # Rastgele sensör verileri üretme
        sicaklik = round(random.uniform(20.0, 26.0), 1)
        nem = round(random.uniform(40.0, 60.0), 1)

        # Verileri ilgili hiyerarşik topic'lere publish etme
        client.publish("ev/oturma_odasi/sicaklik", str(sicaklik))
        client.publish("ev/oturma_odasi/nem", str(nem))

        print(f"Gönderildi -> Sıcaklık: {sicaklik} °C | Nem: %{nem}")
        
        # 3 saniye bekle
        time.sleep(3)

except KeyboardInterrupt:
    print("\nVeri gönderimi durduruldu.")
    client.disconnect()