# z2o-core 1.0.0

kullanıcının kendi iş akışları, kaynaklı araştırma ve sistemin bakımı. Her işin sonunda devreye girenler burada.

| Skill | Ne yapar | Örnek istek | Kaynak |
|---|---|---|---|
| `z2o-core:arastirma` | Kaynaklı araştırma: derin web araştırması, şirket ve kişi dosyası, pazar büyüklüğü, patent, literatür, Gmail, Drive, Slack ve Asana'da iç arama. | "Kozmela hakkında görüşme öncesi dosya hazırla" | alirezarezvani/claude-skills |
| `z2o-core:humanizer` | Yapay zekâ izlerini bulur ve metni insan yazmış gibi yeniden yazar; Türkçe ve İngilizce, iş metinleri için profesyonel metin yolu (blader/humanizer v3.1, avoid-ai-writing ve sepia). | "Bu LinkedIn yazısı robotik geliyor, insanileştir" | z2o-cowork-kit |
| `z2o-core:katalog-tazeleme` | Kit kaynaklarının ve Benimse/Dene öğelerinin yeni sürümlerini, lisans ve fiyat değişikliklerini bulur; yeni kaynağı güvenlik taramasından geçirir. | "Katalogda güncellenen repolar var mı" | Kit (özel yazım) |
| `z2o-core:marka-sesi` | Doğru ses kartını (çekirdek, ürün, kitle katmanı) yükler ve metni ona göre yazdırır; kartı olmayan marka için taslak kart çıkarır. | "MathHop okul broşürü metnini marka sesine uygun yaz" | Kit (özel yazım) |
| `z2o-core:memory-graph-kayit` | Önemli işten sonra memory-graph'a oturum notu, log girişi ve varlık güncellemesi yazar; raw/ klasörüne bırakılan kaynakların işlenme kuralları da burada. | "Bugünkü kararları memory-graph'e işle" | Kit (özel yazım) |
| `z2o-core:memory-graph-lint` | memory-graph'ın sağlığını ölçer: kırık bağlantı, log'suz oturum, eski ad, bayat varlık, gizli bilgi, bekleyen ham kaynak ve açık çelişki; rapor ve düzeltme önerisi. | "memory-graph'ı kontrol et" | Kit (özel yazım) |
| `z2o-core:orkestra` | Ana oturum Opus-class orchestrator iken çok adımlı işi orkestra olarak yürütür: Haiku keşifçi bulur, Sonnet uygulayıcı üretir, Opus denetçi ayrı bağlamda kontrol eder; son karar Opus-class orchestrator'da. | "Bu teklif paketini orkestra modunda hazırla" | Kit (özel yazım) |
| `z2o-core:sistem-denetimi` | Cowork kurulumunu beklenen durumla karşılaştırır: plugin'ler, skill listesi bütçesi, bağlayıcılar, zamanlanmış görevler, ses kartı ve kit sapması. | "Aylık sistem denetimini çalıştır" | Kit (özel yazım) |
| `z2o-core:teslim-kontrolu` | Taslaktan önce kabul defteri; sonra betik taraması (yer tutucu, iç not, uzun tire, ad ve sayı tutarlılığı, müşteri sızıntısı), kalite denetçisi ajanı ve yüksek riskte Çapraz Göz hakemleri. | "Bu teklifin son kontrolünü yap, müşteriye gidecek" | Kit (özel yazım) |
| `z2o-core:z2o-setup` | Dinamik Cowork OS kurulumu: işe göre plugin seçimi, evrim, taşınabilir bellek, CLAUDE.md, model yönlendirme | "z2o-cowork-kit kurulumunu B2B SaaS işime göre kişiselleştir" | Kit (özel yazım) |

| Komut | Ne yapar | Çalışma |
|---|---|---|
| `/z2o-core:haftalik-retro` | Haftanın oturumlarında tekrar eden düzeltmeleri ve süreç derslerini bulur, kanıtlı kural yamaları önerir; hiçbirini kendisi uygulamaz. | Cuma zamanlanmış görev; onay numaralarla |
| `/z2o-core:kurulum-rehberi` | Etkileşimli kurulum, evrim, olmazsa olmazlar ve model ayarı rehberi | Etkileşimli (tailor, evolve, must-haves, models) |
| `/z2o-core:wiki-besle` | memory-graph/raw/ klasörüne bırakılan kaynaklardan olguları çıkarır, kaynağa karşı doğrular, varlık sayfalarına yazar, kaynağı raw/_islendi/ altına taşır; 8 Ekim'e kadar deneme modu. | Hafta içi akşam zamanlanmış görev |

Ajanlar (alt ajan tanımları, `agents/`): `z2o-core:gorsel-denetci`, `z2o-core:hakem-hibe`, `z2o-core:hakem-musteri`, `z2o-core:hakem-yatirimci`, `z2o-core:iddia-dogrulayici`, `z2o-core:kalite-denetcisi`, `z2o-core:kaynak-okuyucu`, `z2o-core:kesifci`, `z2o-core:uygulayici`

Kurulum: Cowork, Customize, Plugins, dosyadan yükle (`dist/` altındaki .plugin). Güncelleme: kitte değişiklik, `python3 tools/build.py --package`, yeni dosyayı yükle.
