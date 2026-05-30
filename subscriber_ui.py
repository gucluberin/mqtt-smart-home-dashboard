import gradio as gr
import paho.mqtt.client as mqtt
import threading

# Arayüzde göstereceğimiz anlık verileri tutan sözlük
guncel_veriler = {
    "sicaklik": "Veri bekleniyor...",
    "nem": "Veri bekleniyor..."
}

# Mesaj geldiğinde tetiklenecek fonksiyon
def mesaj_geldi(client, userdata, msg):
    topic = msg.topic
    payload = msg.payload.decode("utf-8")
    
    if topic == "ev/oturma_odasi/sicaklik":
        guncel_veriler["sicaklik"] = f"{payload} °C"
    elif topic == "ev/oturma_odasi/nem":
        guncel_veriler["nem"] = f"% {payload}"
    
    print(f"Yeni Mesaj: {topic} -> {payload}")

# MQTT dinleme işlemini arka planda çalıştıracak fonksiyon
def mqtt_baslat():
    # GÜNCELLEME 1: Paho-MQTT v2.0 uyumluluğu için sürüm belirtildi
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "AkilliEv_Paneli")
    client.on_message = mesaj_geldi
    
    # Broker'a bağlan ve topic'lere abone ol
    client.connect("localhost", 1883)
    client.subscribe("ev/oturma_odasi/sicaklik")
    client.subscribe("ev/oturma_odasi/nem")
    
    # Sürekli dinle
    client.loop_forever()

# MQTT'yi ayrı bir thread olarak başlatıyoruz
mqtt_thread = threading.Thread(target=mqtt_baslat, daemon=True)
mqtt_thread.start()

# Arayüzün güncel verileri çekmesi için fonksiyon (ikisini birden döndürür)
def verileri_getir():
    return guncel_veriler["sicaklik"], guncel_veriler["nem"]

# GRADIO WEB ARAYÜZÜ TASARIMI (GÜNCELLEME 2: Tema uyarısı giderildi)
with gr.Blocks() as arayuz:
    gr.Markdown("<h1 style='text-align: center;'>🏠 Akıllı Ev İzleme Paneli (MQTT)</h1>")
    gr.Markdown("Bu panel, MQTT Broker üzerinden **ev/oturma_odasi/#** topic'lerini dinleyerek anlık güncellenir.")
    
    with gr.Row():
        kutu_sicaklik = gr.Textbox(label="Oturma Odası Sıcaklık 🌡️", interactive=False, text_align="center")
        kutu_nem = gr.Textbox(label="Oturma Odası Nem 💧", interactive=False, text_align="center")
    
    # GÜNCELLEME 3: Gradio 6.0 "every" parametresi yerine Timer eklendi
    zamanlayici = gr.Timer(1)
    zamanlayici.tick(verileri_getir, outputs=[kutu_sicaklik, kutu_nem])

# Web sunucusunu başlat
if __name__ == "__main__":
    arayuz.queue().launch()