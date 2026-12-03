---
description: Kod tabanında güvenlik açıklarını, hardcoded sırları ve giriş doğrulama eksiklerini denetler.
---
Mevcut çalışma alanındaki tüm Python dosyalarını analiz et:
1. Sabit kodlanmış (hardcoded) API anahtarı, parola veya gizli bilgi var mı kontrol et.
2. Kullanıcı girdilerinin doğrulanmadığı (örneğin input(), eval(), sıfıra bölme veya tip hataları) noktaları bul.
3. Bulgularını önem derecesine göre (Yüksek / Orta / Düşük) listele ve çözüm öner.
