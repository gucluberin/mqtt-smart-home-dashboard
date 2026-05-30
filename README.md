# BIL214 MQTT Akıllı Ev Projesi

Bu repo BIL214 Bilgisayar Ağları dersi proje ödevi için oluşturulmuştur. Projede MQTT protokolü kullanarak publish-subscribe mantığıyla çalışan bir haberleşme sistemi yapıldı. Senaryo olarak akıllı ev sistemi (sıcaklık ve nem sensörleri) seçildi. Ek olarak verileri anlık görmek için basit bir web arayüzü eklendi.

Kullanılan araçlar:
- Python 
- Mosquitto MQTT Broker (localhost üzerinden 1883 portu)
- paho-mqtt kütüphanesi
- gradio (arayüz için)

## Kurulum ve Gereksinimler

Projeyi bilgisayarınızda çalıştırmak için öncelikle Mosquitto'nun kurulu ve arka planda çalışıyor olması gerekiyor.

Gerekli python kütüphanelerini kurmak için şu komutu kullanabilirsiniz:
pip install paho-mqtt==1.6.1 gradio

## Çalıştırma Adımları

Proje iki ayrı dosyadan oluşuyor, o yüzden iki farklı terminal penceresi kullanmanız gerekecek.

1. İlk önce arayüzü başlatalım. Terminalde projenin olduğu dizine gidip şunu yazın:
python subscriber_ui.py

Bu komut çalışınca size bir adres verecek (genelde http://127.0.0.1:7860). Tarayıcıdan bu adrese girip arayüzü açık bırakın.

2. Veri akışını başlatmak için yeni bir terminal açın ve şunu çalıştırın:
python publisher.py

Bu kod çalışmaya başladığında her 3 saniyede bir rastgele sıcaklık ve nem verisi üretip broker'a yollayacaktır. Tarayıcıdaki arayüze dönerseniz sayfayı yenilemeden değerlerin değiştiğini görebilirsiniz. Veri akışını durdurmak isterseniz publisher terminalinde ctrl+c yapabilirsiniz.

## Dosya Yapısı
- publisher.py: Veri üreten ve topic'lere (ev/oturma_odasi/sicaklik vb.) publish eden kod.
- subscriber_ui.py: İlgili topic'leri dinleyip web arayüzünde gösteren kod.
