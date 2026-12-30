# z2o-operasyon 1.0.0

Günlük işletme: tedarikçi ve süreç, müşteri desteği, işe alım ve ekip, gelen kutusu ve toplantılar.

| Skill | Ne yapar | Örnek istek | Kaynak |
|---|---|---|---|
| `z2o-operasyon:insan-kaynaklari` | İş ilanı, mülakat döngüsü, aday eleme, teklif, işe başlama, performans değerlendirme, ücret ve opsiyon. | "Bilgisayarlı görü mühendisi için iş ilanı ve mülakat planı hazırla" | Kit (özel yazım) |
| `z2o-operasyon:operasyon` | Tedarikçi değerlendirme ve Çin tedariki, süreç dokümanı ve runbook, olay akışı (ilk saatten kapanış raporuna), durum raporu, proje riski, müşteri destek yanıtları. | "Üç kamera tedarikçisini TCO ve riskle karşılaştır" | Kit (özel yazım) |
| `z2o-operasyon:teknik-dokuman` | Müşteriye ve entegratöre giden teknik doküman: entegrasyon kılavuzu, API dokümanı, sistem tasarımı, ADR, sürüm notu, kabul testi, teslim dokümanı. | "Pilot için kabul testi planı hazırla" | Kit (özel yazım) |
| `z2o-operasyon:verimlilik` | Gelen kutusu triyajı, günlük ve haftalık özet, toplantı gündemi ve notu, haftalık gözden geçirme, odak blokları, hafta denetimi, prompt iyileştirme, devir notu ve bağlam paketi. | "Gelen kutumu tara, cevap bekleyenleri çıkar" | anthropics/knowledge-work-plugins |

| Komut | Ne yapar | Çalışma |
|---|---|---|
| `/z2o-operasyon:ajan-masasi` | Asana'daki Z2O Agent Desk projesinin Yapılacak bölümünden en fazla 3 görevi işler, dosyasını kaydeder, yorum yazar ve İncelemede'ye taşır; tamamlamak kullanıcıda. | Önce: /z2o-operasyon:ajan-masasi kurulum; sonra hafta içi zamanlanmış görev |
| `/z2o-operasyon:toplanti-pilotu` | Sabah: bugünkü dış toplantıların brifleri Workspace Desk'e. Sonra: kararlar, aksiyonlar, takip e-postası taslağı ve Asana önerisi. | Hafta içi sabah zamanlanmış görev; elle: /z2o-operasyon:toplanti-pilotu sonra <toplantı> |

Ajanlar (alt ajan tanımları, `agents/`): `z2o-operasyon:toplanti-hazirlik`

Kurulum: Cowork, Customize, Plugins, dosyadan yükle (`dist/` altındaki .plugin). Güncelleme: kitte değişiklik, `python3 tools/build.py --package`, yeni dosyayı yükle.
