# Akilli Kampus Agi ve IoT Altyapisi (g05)

Bu depo, g05 grubunun izole aglar, Docker Compose altyapisi, IoT/MQTT akisi ve guvenlik kanitlari iceren ortak calisma alanidir.

## Ag Mimarisi ve Alt Aglar
- users (10.77.10.0/24): Kullanici istemcileri (client1, client2) ve proxy arayuzu (10.77.10.10)
- devices (10.77.20.0/24): Sensor dugumleri (sensor1, sensor2) ve broker arayuzu (10.77.20.10)
- backend (10.77.30.0/24, internal: true): Ic servisler (app1, app2, collector) ile proxy/broker ic baglantilari; dis internete dogrudan cikis kapali

## Hizli Baslangic
- Ortam degiskenlerini kopyala: cp .env.example .env
- Servisleri baslat: ./scripts/start.sh
- Ag yalitimini ve yasaklari test et: ./scripts/net-audit.sh | tee evidence/net-audit.txt
- Servisleri kapat / sifirla: ./scripts/stop.sh veya ./scripts/reset.sh

## Depo Duzeni
- compose.yaml: Servisler, sabit IP atamalari ve izole kopru aglari
- docs/contract.md: Ortak grup sozlesmesi ve port/ag kurallari
- scripts/: start.sh, stop.sh, reset.sh ve net-audit.sh betikleri
- evidence/: Dogrulama ve yasak testi ciktilari

## Teslim ve Guvenlik Hijyeni
.env, *.key, *.pem, evidence/*.pcap ve sanal makine disk/imaj dosyalari (.vdi, .iso) repoya ve teslim arsivine dahil edilmez.
