# z2o-strateji 1.0.0

Yatırımcı, yönetim kurulu, finans, rekabet, C-suite danışmanlığı, ürün yönetimi, hibe ve veri analizi.

| Skill | Ne yapar | Örnek istek | Kaynak |
|---|---|---|---|
| `z2o-strateji:ajan-tasarimi` | Yapay zekâ ajanını koddan önce tasarlar ya da mevcut tasarımı denetler: gerekli mi, görev, araçlar, insan onayı, korkuluklar, test seti, maliyet tavanı. | "Müşteri destek ajanımızın spec'ini ve test setini hazırla" | Kit (özel yazım) |
| `z2o-strateji:board-deck` | Yatırımcı ve yönetim kurulu sunumu, yatırımcı güncellemesi, yönetici özeti, sunum incelemesi, data room ve due diligence hazırlığı. | "RetailAI için yatırımcı data room'unu hazırla" | alirezarezvani/claude-skills |
| `z2o-strateji:competitive-intel` | Rakip profili, ürün sökümü, konumlandırma haritası, fiyat karşılaştırması ve battlecard; Similarweb verisiyle; haftalık izleme /z2o-strateji:pazar-nobeti ile. | "DermSense rakiplerini karşılaştır" | alirezarezvani/claude-skills |
| `z2o-strateji:financial-model` | Finansal model, birim ekonomi, nakit ve pist, DCF, NPV ve IRR, yatırım turu ve seyrelme, bütçe sapma analizi. | "FlowYoga Series A için 3 yıllık model kur" | alirezarezvani/claude-skills |
| `z2o-strateji:hibe-basvurusu` | TÜBİTAK (1501, 1507, 1707, 1711), EIC Accelerator ve Horizon Europe başvurusu: uygunluk, uyum matrisi, bütçe, anlatı, pazar büyüklüğü ve gönderim öncesi sahte hakem. | "KidMove için 1507 başvurusunu planla" | anthropics/knowledge-work-plugins |
| `z2o-strateji:saas-metrics` | MRR, churn, NRR, CAC, LTV, geri ödeme süresi ve quick ratio hesaplar, kıyaslar. | "EventFlow'un SaaS metriklerini hesapla" | alirezarezvani/claude-skills |
| `z2o-strateji:scenario-planning` | Birden çok değişkenli ne-olur-eğer senaryoları ve erken uyarı tetikleyicileri. | "Ana müşteri 6 ay gecikirse nakit senaryosu" | alirezarezvani/claude-skills |
| `z2o-strateji:urun-yonetimi` | Ürün keşfi (fırsat ağacı, varsayım haritası, deney kartı), PRD ve spec, uç durum avı, yol haritası, RICE önceliklendirme, kullanıcı araştırması sentezi, ürün metrikleri, oyun tasarımı. | "MathHop'in bir sonraki özelliği için PRD yaz" | alirezarezvani/claude-skills |
| `z2o-strateji:veri-analizi` | CSV, Excel veya SQL verisiyle analiz: keşif, istatistik, pilot ve A/B sonucu, doğrulama, dashboard. | "RetailAI pilot verisini kontrol grubuyla karşılaştır" | anthropics/knowledge-work-plugins |
| `z2o-strateji:yonetim-danismani` | CEO, CTO, CPO, CMO, yapay zekâ ve veri yöneticisi gibi C-suite bakış açıları; kurul toplantısı, stres testi, pre-mortem ve red team, kurucu sorgusu, zor karar, OKR, M&A, kültür. | "RetailAI için yatırım mı alalım, gideri mi kısalım; kurul toplantısı yap" | alirezarezvani/claude-skills |

| Komut | Ne yapar | Çalışma |
|---|---|---|
| `/z2o-strateji:hibe-hatti` | Çağrı metninden incelenmiş .docx ve .pdf başvuruya: çağrı spec'i, git/gitme, kanonik rakamlar, paralel bölüm taslakları, tutarlılık, sahte hakem, Çapraz Göz, marka sesi; iki onay kapısı, asla göndermez. | Elle: /z2o-strateji:hibe-hatti <çağrı metni ya da URL> |
| `/z2o-strateji:hibe-radari` | TÜBİTAK, KOSGEB, Ankara Kalkınma Ajansı, EIC, Horizon Europe ve Eurostars'ta yeni, değişen ya da 60 gün içinde kapanan çağrıları ürünlerle eşleştirir; bakim/hibe-radari/ altına rapor. | Haftalık zamanlanmış görev |
| `/z2o-strateji:pazar-nobeti` | İzleme listesindeki rakiplerde eşik üstü değişiklikleri (fiyat, paket, ürün, yatırım, işe alım, mağaza) kaynaklı raporlar; battlecard değişikliklerini yalnız önerir. | Pazartesi zamanlanmış görev; ilk çalışma elle |

Ajanlar (alt ajan tanımları, `agents/`): `z2o-strateji:hibe-gozcusu`, `z2o-strateji:kirmizi-takim`, `z2o-strateji:pazar-gozcusu`

Kurulum: Cowork, Customize, Plugins, dosyadan yükle (`dist/` altındaki .plugin). Güncelleme: kitte değişiklik, `python3 tools/build.py --package`, yeni dosyayı yükle.
