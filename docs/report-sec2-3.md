# Rapor Taslagi - Bolum 2 ve Bolum 3 (g05)

## Bolum 2: Ag Mimarisi, Alt Ag Plani ve Iletisim Kurallari
g05 grubu icin tasarlanan akilli kampus agi, kullanici trafigini, IoT cihazlarini ve arka uc servislerini birbirinden ayirmak amaciyla uc izole Docker kopru agi uzerine kurulmustur. Ortak sozlesme (docs/contract.md) geregi ek ortak varsayilan ag kullanilmaz ve backend agi internal: true olarak tanimlanir.

- users (10.77.10.0/24): Kullanici istemcileri (client1: 10.77.10.11, client2: 10.77.10.12) ve proxy arayuzu (10.77.10.10).
- devices (10.77.20.0/24): Sensor dugumleri (sensor1: 10.77.20.11, sensor2: 10.77.20.12) ve MQTT broker cihaz agi arayuzu (broker: 10.77.20.10).
- backend (10.77.30.0/24, internal: true): Uygulama ve toplama servisleri (app1: 10.77.30.11, app2: 10.77.30.12, collector: 10.77.30.21) ile proxy (10.77.30.10) ve broker (10.77.30.20) ic baglantilari.

### Erisim ve Yalitim Kurallari
- IP yonlendirme kapali: proxy ve broker servislerinde net.ipv4.ip_forward: "0" ayarlanarak aglar arasi kontrolsuz yonlendirme engellenir.
- Host port kisiti: app1, app2, broker ve collector dogrudan ana makine portlarina acilmaz; yalnizca proxy icin 127.0.0.1:8443:443 eslemesi tanimlanir.
- Imaj sabitleme: compose.yaml icinde latest etiketi yerine sabit surumler (caddy:2.8.4-alpine, alpine:3.20, python:3.12-alpine, eclipse-mosquitto:2.0.20) tercih edilir.

## Bolum 3: Kurulum Ortami, Surumler ve Dogrulama Kanitlari
Altyapi calismalari VirtualBox uzerinde calisan Ubuntu LTS sanal makinesinde (kampus-ag-g05), feat/infra-network dalinda yurutulmustur. Resmi Docker deposundaki paket uyusmazligi nedeniyle Ubuntu deposundaki docker.io ve docker-compose-v2 paketleri kurulmus ve sudo systemctl enable --now docker ile servis aktif hale getirilmistir.

### Ortam ve Surum Bilgileri
- OS: Ubuntu 26.04.1 LTS
- Kernel: 7.0.0-56-generic
- Docker: Docker version 29.1.3, build 29.1.3-0ubuntu4.1
- Compose: Docker Compose version 2.40.3+ds1-0ubuntu1

### Kullanilan Bilesenler ve Dosyalar
- Yapilandirma: compose.yaml, .env.example, docs/contract.md, README.md
- Yasam dongusu betikleri: scripts/start.sh, scripts/stop.sh, scripts/reset.sh, scripts/net-audit.sh
- Kanit ciktisi: evidence/net-audit.txt

### Dogrulama ve Negatif Test Ozeti
- Ag denetimi: kampus-repo_backend aginin internal=true oldugu docker network inspect ile dogrulanmistir.
- Negatif test 1 (client1 -> app1 10.77.30.11:8080): Engellendi (PASS: client1 blocked from app1).
- Negatif test 2 (sensor1 -> app1 10.77.30.11:8080): Engellendi (PASS: sensor1 blocked from app1).
- Git ve teslim hijyeni: Degisiklikler aleynatgz:feat/infra-network dalindan aysnurciftci:main hedefine PR #2 olarak acilmistir; .env, *.key, *.pem, evidence/*.pcap ve VM disk/imaj dosyalari (.vdi, .iso) kapsam disi birakilmistir.
