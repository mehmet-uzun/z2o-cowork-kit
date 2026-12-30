# Prompt listeleri eşlemesi (2026-12-23)

İki listenin konuları kit bileşenleriyle eşlendi. Numaralar listelerdeki sıradır. "Yeni" 0.7.0 ile, "Yeni (0.8.0)" listelerin prompt metinlerini de içeren derlemeyle ikinci karşılaştırmada geldi. İkinci turda konu değil, her promptun istediği çıktı ayrıntısı arandı; metinler kopyalanmadı.

## Mühendislik ve kurucu listesi (96)

| No | Konu | Karşılık |
|---|---|---|
| 01-11 | Kodlama, Claude Code iş akışları | Claude Code tarafı (agentic-master) |
| 12 | Oturum devri | z2o-operasyon:verimlilik, handoff |
| 13-18 | MVP kapsamı, doğrulama, lansman | z2o-strateji:urun-yonetimi, z2o-strateji:yonetim-danismani, z2o-pazarlama:marketing-strategy; yeni (0.8.0): urun-yonetimi, mvp-plani; ödeme kodu Claude Code |
| 19-21, 23, 24 | Ajan spec'i, araçlar, çok ajan, test seti, korkuluk | Yeni: z2o-strateji:ajan-tasarimi |
| 22 | Süreç otomasyonu | z2o-operasyon:operasyon, automation-governance |
| 25, 26, 29, 30 | PRD, hikâye, karar notu, yol haritası | z2o-strateji:urun-yonetimi, z2o-strateji:yonetim-danismani |
| 27 | Uç durum avı | Yeni referans: urun-yonetimi, uc-durum-avi |
| 28, 37-42, 62, 85 | API tasarımı, teknik yazı, teknik not, sistem tasarımı | Yeni: z2o-operasyon:teknik-dokuman (repo içi README Claude Code); 41 için tutorial türü 0.8.0 ile eklendi |
| 31-34, 36 | Hata ayıklama | Claude Code |
| 35, 57, 59 | Canlı olay, kontrol listesi, postmortem | Yeni referans: operasyon, olay-akisi; runbook, postmortem |
| 43-48 | Araştırma, karşılaştırma, öğrenme | z2o-core:arastirma; öğrenme planı için kit skill'i yok, hesap skill'i learn |
| 49 | Prompt iyileştirme | Yeni (0.8.0): verimlilik, prompt-iyilestirme; skill ve ajan dosyası için sistem-denetimi, writing-for-agents |
| 50 | Bağlam paketi | Yeni referans: verimlilik, baglam-paketi |
| 51, 52 | Not, toplantı | z2o-operasyon:verimlilik |
| 54 | İş akışı denetimi | Yeni (0.8.0): verimlilik, hafta-denetimi |
| 53 | Veri analizi | z2o-strateji:veri-analizi |
| 55, 56, 58, 60, 86-90 | Yayın, CI/CD, izleme, ölçekleme, tehdit modeli | Claude Code |
| 61, 66 | Yatırımcı güncellemesi, seçenek notu | z2o-strateji:board-deck, z2o-strateji:yonetim-danismani |
| 63, 64 | Kapsam itirazı, belirsizlikle tahmin | Yeni: z2o-satis:efor-kapsam |
| 65 | Toplantı hazırlığı | z2o-operasyon:toplanti-pilotu, z2o-satis:discovery-call |
| 67, 68, 70, 72 | İşe alım | z2o-operasyon:insan-kaynaklari |
| 69, 71 | Aday ödevi, deneme mülakatı | Yeni (0.8.0): insan-kaynaklari, ev-odevi |
| 73, 75-78 | Ritim, pist, tedarikçi, SOP, risk | z2o-strateji ve z2o-operasyon hub'ları |
| 74 | KPI tanımı | Yeni (0.8.0): veri-analizi, kpi-karti |
| 79-84 | Geliştirici içeriği | z2o-pazarlama:icerik-uretimi, z2o-pazarlama:sosyal-medya; 80 ve 84 için yeni (0.8.0): kurucu-gonderi-turleri |
| 91-96 | Kişisel plan | z2o-operasyon:verimlilik, z2o-strateji:yonetim-danismani; 95 için yeni (0.8.0): hafta-denetimi, devir ve hayır mesajları |

## Pazarlama listesi (150)

| No | Konu | Karşılık |
|---|---|---|
| 1-15 | Marka ve konumlandırma | z2o-pazarlama:marketing-strategy, z2o-core:marka-sesi; 12 (kanıt envanteri) yeni referans musteri-kaniti; 7-11, 14, 15 yeni (0.8.0): marketing-strategy, marka-anlatisi |
| 16-30 | Satış sayfası, teklif, garanti | z2o-pazarlama:copywriting, z2o-pazarlama:pricing, z2o-pazarlama:page-cro |
| 31-45 | LinkedIn gönderileri | z2o-pazarlama:sosyal-medya; gönderi türü seçimi yeni (0.8.0): kurucu-gonderi-turleri |
| 46-60 | Reklam metni | z2o-pazarlama:paid-ads; kitleye göre metin ve konuşmalı senaryo yeni (0.8.0): konusmali-reklam |
| 61-75 | Lead magnet | z2o-pazarlama:buyume-deneyleri, lead-magnets; içeriğin yazımı yeni (0.8.0): lead-magnet-yazimi |
| 76-84, 89, 90 | Hoş geldin, öğretici, geri kazanım e-postaları | z2o-pazarlama:email-sequence |
| 85-88 | Lansman ve son çağrı e-postaları | Yeni referans: email-sequence, lansman-dizisi |
| 91-105 | Webinar | z2o-pazarlama:marketing-strategy, events ve webinar-funnel; akış, slayt, e-posta ve soru hazırlığı yeni (0.8.0): webinar-paketi |
| 106, 114-116 | Kısa video | z2o-pazarlama:icerik-uretimi, z2o-pazarlama:sosyal-medya |
| 107, 118-120 | Uzun konuşma, klip, YouTube planı, başlık ve kapak | Yeni (0.8.0): icerik-uretimi, youtube-ve-klip |
| 108-113, 117 | Satış videosu, demo | Yeni referans: icerik-uretimi, satis-videosu |
| 121, 122, 124-131, 134, 135 | Sıcak mesaj, referans isteği, tıkanan yazışma | Yeni referans: cold-outreach, sicak-mesaj |
| 123, 132, 133 | Soğuk mesaj, ortaklık, podcast | z2o-satis:cold-outreach, z2o-pazarlama:marketing-strategy |
| 136-150 | Müşteri yorumu ve vaka | Yeni referans: icerik-uretimi, musteri-kaniti |
