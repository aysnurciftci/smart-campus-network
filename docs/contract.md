# Akıllı Kampüs Ağı — Ortak Teknik Sözleşme

- Ortam: Tek Linux makinesi veya Linux VM; tüm servisler aynı makinede çalışır.
- Ağlar: users (10.77.10.0/24: client1, client2, proxy), devices (10.77.20.0/24: sensor1, sensor2, broker), backend (10.77.30.0/24, internal: true: proxy, app1, app2, broker, collector). Ortak varsayılan ağ kullanılmaz.
- Yönlendirme: proxy ve broker IP yönlendiricisi olarak yapılandırılmaz.
- Web & TLS: portal.gXX.test üzerinden HTTPS (yerel CA doğrulamalı, curl -k kullanılmaz); app1/app2 ayrı kimlik döndürür, /health 200 verir.
- MQTT & Sensör: MQTT 5.0 + TLS (8883), anonim erişim kapalı, CA ve hostname doğrulaması açık; konu deseni campus/gXX/..., JSON alanları: sensor_id, seq, sent_at, value.
- Deney & Metrik: P0 (gecikme yok, %0 kayıp), P1 (50 ms çıkış gecikmesi, %0 kayıp), P2 (50 ms çıkış gecikmesi, %1 kayıp); HTTP p95 için ceil(0,95 x n), her profilde 3 tekrar.
- Teslim: BA_2026_2027_grupNo.zip içinde özel anahtar, parola, CA private key, VM diski ve imaj olmaz; rapor 10-15 sayfa, video 8-10 dakika.
