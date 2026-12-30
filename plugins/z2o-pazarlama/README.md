# z2o-pazarlama 1.0.0

Uygulamalar (FlowYoga, SleepSpark, KidMove) ve B2B ürünler için pazarlama. Higgsfield, Postiz, OpenRush ve Windsor.ai bağlayıcılarını kullanır.

| Skill | Ne yapar | Örnek istek | Kaynak |
|---|---|---|---|
| `z2o-pazarlama:app-conversion` | Onboarding, aktivasyon, paywall ve deneme-ücretli dönüşümünü iyileştirir; paywall sonrası abonelik yaşam döngüsü, yenileme ve geri kazanım; Superwall ve RevenueCat. | "SleepSpark paywall'unu iyileştir" | coreyhaines31/marketingskills |
| `z2o-pazarlama:aso` | App Store ve Google Play sayfasını denetler; anahtar kelime, metadata, yerelleştirme ve yorum analizi betikleriyle; Apple Ads, özel ürün sayfaları, red yanıtı ve puan isteme zamanlaması. | "FlowYoga'nin App Store sayfasını denetle" | coreyhaines31/marketingskills |
| `z2o-pazarlama:buyume-deneyleri` | A/B testi tasarımı ve anlamlılık, referans programı, churn önleme, lead magnet, ücretsiz araç stratejisi. | "FlowYoga paywall testi için örneklem büyüklüğünü hesapla" | coreyhaines31/marketingskills |
| `z2o-pazarlama:buyume-raporu` | Haftalık büyüme raporu: reklam, SEO, trafik ve sosyal veriyi toplar, değişimi hesaplar, aksiyon önerir; .docx ve .pdf. | "Geçen haftanın büyüme raporunu hazırla" | Kit (özel yazım) |
| `z2o-pazarlama:copywriting` | Açılış sayfası, App Store, başlık, CTA, broşür ve uygulama içi mikro metin yazar, mevcut metni düzeltir. | "EventFlow ana sayfa başlığı için 5 seçenek öner" | coreyhaines31/marketingskills |
| `z2o-pazarlama:email-sequence` | Hoş geldin, onboarding, deneme, lansman, geri kazanım ve B2B takip e-posta dizileri; teslim edilebilirlik denetimi. | "MathHop okul deneme süreci için 5 e-postalık dizi yaz" | coreyhaines31/marketingskills |
| `z2o-pazarlama:gorsel-video-uretimi` | Higgsfield ile reklam görseli, ekran görüntüsü, sosyal görsel ve kısa video üretir; krediyi planlar, çocuk görseli üretmez. | "FlowYoga için 2 Reels kreatifi üret" | Kit (özel yazım; referanslar marketingskills) |
| `z2o-pazarlama:icerik-uretimi` | Uzun içerik: makale, blog, bülten, vaka çalışması ve müşteri kanıtı (görüşme, izin, alıntı defteri), basın bülteni, video ve satış videosu senaryosu, kurucu yazısı. | "DermSense için bir vaka çalışması yaz" | alirezarezvani/claude-skills |
| `z2o-pazarlama:marketing-strategy` | Pazarlama planı, konumlandırma ve mesaj, lansman, kampanya, PR, etkinlik, ortak pazarlama, müşteri araştırması, webinar metinleri, kurucu hikâyesi ve mesaj evi. | "SleepSpark için 90 günlük büyüme planı çıkar" | coreyhaines31/marketingskills |
| `z2o-pazarlama:page-cro` | Web sayfası, form ve popup dönüşümü: landing, fiyat sayfası, demo talebi, kayıt akışı, persona yürüyüşü. | "DermSense demo talep sayfası neden dönüşmüyor" | coreyhaines31/marketingskills |
| `z2o-pazarlama:paid-ads` | Apple Search Ads, Meta, Google, TikTok ve LinkedIn kampanya kurgusu, platform denetim listeleri, kreatif brifi, ölçüm ve atıf; Windsor.ai verisiyle. | "Geçen haftanın reklam performansını çıkar ve öneri ver" | coreyhaines31/marketingskills |
| `z2o-pazarlama:pricing` | Fiyat ve paket kararları: katman, değer ölçüsü, teklif tasarımı, B2B ve donanım fiyat listesi, indirim kuralları. | "LumenCare paketlerini yeniden fiyatla" | coreyhaines31/marketingskills |
| `z2o-pazarlama:seo` | Teknik ve sayfa içi SEO denetimi, konu kümeleri, içerik brifi, schema, backlink, dizinler, yapay zekâ aramasında görünürlük ve organik trafik düşüşü teşhisi; OpenRush verisiyle. | "DermSense sitesinin SEO denetimini yap" | coreyhaines31/marketingskills |
| `z2o-pazarlama:sosyal-medya` | Sosyal medya gönderileri ve içerik takvimi; LinkedIn kurucu markası, gönderi biçimleri, strateji ve analitik, topluluk, influencer; Postiz'e taslak olarak kaydeder. | "Önümüzdeki hafta için LinkedIn içerik takvimi hazırla" | coreyhaines31/marketingskills |

| Komut | Ne yapar | Çalışma |
|---|---|---|
| `/z2o-pazarlama:icerik-motoru` | plan.md'deki markalar için haftalık gönderiler: konu, taslak, iddia kontrolü, marka sesi, görsel; Postiz taslağı ya da dosya; asla yayınlamaz. | Elle; Postiz bağlanınca haftalık görev |

Kurulum: Cowork, Customize, Plugins, dosyadan yükle (`dist/` altındaki .plugin). Güncelleme: kitte değişiklik, `python3 tools/build.py --package`, yeni dosyayı yükle.
